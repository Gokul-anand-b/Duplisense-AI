from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from .models import SimilarityResult
from .serializers import SimilarityResultSerializer
from apps.projects.models import Project
from .engine import compute_similarity, run_similarity_scan_for_project
from .translator import SUPPORTED_LANGUAGES, detect_project_language, normalize_language, translate_code

class SimilarityListView(APIView):
    def get(self, request):
        results = SimilarityResult.objects.all().order_by('-similarity_score')
        serializer = SimilarityResultSerializer(results, many=True)
        return Response(serializer.data)

class SimilarityDetailView(APIView):
    def get(self, request, pk):
        try:
            result = SimilarityResult.objects.get(pk=pk)
            serializer = SimilarityResultSerializer(result)
            return Response(serializer.data)
        except SimilarityResult.DoesNotExist:
            return Response({'error': 'Similarity result not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        try:
            result = SimilarityResult.objects.get(pk=pk)
            result.delete()
            return Response({'message': 'Similarity scan deleted successfully'})
        except SimilarityResult.DoesNotExist:
            return Response({'error': 'Similarity result not found'}, status=status.HTTP_404_NOT_FOUND)

class SimilarityScanView(APIView):
    def post(self, request):
        project_id = request.data.get('project_id')
        if not project_id:
            return Response({'error': 'project_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            project = Project.objects.get(pk=project_id)
            result = run_similarity_scan_for_project(project)
            if result:
                return Response(SimilarityResultSerializer(result).data)
        except Project.DoesNotExist:
            return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)


class CrossLanguageTranslationView(APIView):
    """Analyze a similarity match and translate approved reusable source code."""

    def post(self, request, pk):
        try:
            result = SimilarityResult.objects.select_related(
                'source_project', 'similar_project'
            ).get(pk=pk)
        except SimilarityResult.DoesNotExist:
            return Response({'error': 'Similarity result not found'}, status=status.HTTP_404_NOT_FOUND)

        target_language = normalize_language(request.data.get('target_language'))
        if target_language not in SUPPORTED_LANGUAGES:
            return Response({
                'error': 'Unsupported target language. Choose Python, Java, or JavaScript.'
            }, status=status.HTTP_400_BAD_REQUEST)

        recommendation = result.recommendations.first()
        if not recommendation or recommendation.status != 'approved':
            return Response({
                'allowed': False,
                'reason': 'Manager approval is required before code can be translated or reused.',
                'relationship': self._relationship(result),
            }, status=status.HTTP_403_FORBIDDEN)

        relationship = self._relationship(result)
        if relationship['score'] < 40:
            return Response({
                'allowed': False,
                'reason': 'Translation is not recommended because the projects do not show meaningful functional or logical reuse.',
                'relationship': relationship,
            }, status=status.HTTP_200_OK)

        existing_project = result.similar_project
        source_language = detect_project_language(existing_project)
        if not source_language:
            return Response({
                'allowed': False,
                'reason': 'No supported source language (Python, Java, or JavaScript) was found in the existing project.',
                'relationship': relationship,
            }, status=status.HTTP_200_OK)

        segments = list(existing_project.code_segments.all().order_by('id')[:20])
        if not segments:
            from apps.projects.models import ProjectSourceCode
            source_files = ProjectSourceCode.objects.filter(project=existing_project).exclude(content='')[:20]
            segment_payload = [
                {
                    'id': source_file.id,
                    'name': source_file.file_path.rsplit('/', 1)[-1],
                    'file_path': source_file.file_path,
                    'segment_type': 'file',
                    'code_content': source_file.content,
                    'source_language': source_language,
                    'start_line': 1,
                    'end_line': source_file.line_count or 1,
                }
                for source_file in source_files
            ]
        else:
            segment_payload = [
                {
                    'id': segment.id,
                    'name': segment.name,
                    'file_path': segment.file_path,
                    'segment_type': segment.segment_type,
                    'code_content': segment.code_content,
                    'source_language': source_language,
                    'start_line': segment.start_line,
                    'end_line': segment.end_line,
                }
                for segment in segments
            ]

        if not segment_payload:
            return Response({
                'allowed': False,
                'reason': 'No reusable source code was found in the approved existing project.',
                'relationship': relationship,
            }, status=status.HTTP_200_OK)

        translated = []
        for segment in segment_payload:
            translated_code = translate_code(
                segment['code_content'], source_language, target_language
            )
            file_name = segment['file_path'].rsplit('/', 1)[-1]
            if target_language == 'python':
                extension = '.py'
            elif target_language == 'java':
                extension = '.java'
            else:
                extension = '.js'
            base_name = file_name.rsplit('.', 1)[0] if '.' in file_name else file_name
            translated.append({
                **segment,
                'translated_code': translated_code,
                'translated_file_name': base_name + extension,
            })

        return Response({
            'allowed': True,
            'source_language': source_language,
            'target_language': target_language,
            'relationship': relationship,
            'message': 'Meaningful reuse was detected and manager approval is active.',
            'files': translated,
        })

    def _relationship(self, result):
        concepts = result.matched_concepts or []
        technologies = result.matched_technologies or []
        return {
            'score': result.similarity_score,
            'level': result.similarity_level,
            'matched_concepts': concepts,
            'matched_technologies': technologies,
            'existing_project': result.similar_project.title,
            'target_project': result.source_project.title,
            'summary': result.llm_explanation,
        }


class CodeVerificationView(APIView):
    """
    POST /api/similarity/verify-pdf-against-code/
    Accepts an uploaded PDF/DOCX report (or JSON specification payload),
    extracts requirements, and executes cross-modal search against real code segments
    indexed in the FAISS code database.
    """
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        import os
        import tempfile
        from apps.projects.extractor import extract_from_document
        from .code_verifier import verify_document_against_codebase

        uploaded_file = request.FILES.get('file')
        extracted_fields = None

        if uploaded_file:
            ext = os.path.splitext(uploaded_file.name)[1].lower()
            if ext not in ['.pdf', '.docx', '.doc', '.txt', '.md']:
                return Response({'error': f"Unsupported file format: {ext}"}, status=status.HTTP_400_BAD_REQUEST)

            tmp_path = None
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                    for chunk in uploaded_file.chunks():
                        tmp.write(chunk)
                    tmp_path = tmp.name

                parsed = extract_from_document(tmp_path)
                extracted_fields = parsed.get('extracted_fields', {})
            finally:
                if tmp_path and os.path.exists(tmp_path):
                    try:
                        os.remove(tmp_path)
                    except Exception:
                        pass
        else:
            extracted_fields = request.data.get('extracted_fields') or request.data

        if not extracted_fields:
            return Response({'error': 'No document file or extracted specification provided.'}, status=status.HTTP_400_BAD_REQUEST)

        exclude_project_id = request.data.get('exclude_project_id')
        try:
            if exclude_project_id:
                exclude_project_id = int(exclude_project_id)
        except (ValueError, TypeError):
            exclude_project_id = None

        verification_result = verify_document_against_codebase(extracted_fields, exclude_project_id=exclude_project_id, top_k=6)
        verification_result['extracted_specifications'] = {
            'title': extracted_fields.get('title'),
            'description': extracted_fields.get('description'),
            'technologies': [
                t for group in ['programming_languages', 'frameworks', 'database_tech', 'apis_used', 'ai_ml_tech']
                for t in (extracted_fields.get(group) if isinstance(extracted_fields.get(group), list) else [])
            ]
        }

        return Response(verification_result, status=status.HTTP_200_OK)
