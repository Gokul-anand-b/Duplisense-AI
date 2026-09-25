"""
Generate a 2-column database tables report with:
Column 1: Table / Entity Name
Column 2: Purpose and Fields
"""

import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def create_2column_db_report():
    doc = Document()

    # Style
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(10.5)
    font.color.rgb = RGBColor(30, 41, 59)

    h1 = doc.add_heading("3.3 DATABASE DESIGN — ENTITY TABLES & PURPOSE WITH FIELDS", level=2)
    doc.add_paragraph(
        "The DupliSense AI relational database is engineered in Third Normal Form (3NF) to support multi-modal project "
        "ingestion, AST code segment indexing, vector similarity storage, and managerial reuse governance. "
        "Table 3.3 delineates all 12 database tables, their specific functional purpose in the system, and their complete field schemas."
    )

    headers = ["Table / Entity Name", "Purpose & Schema Fields"]
    
    data = [
        [
            "accounts_department\n(Department)",
            "Purpose: Models top-level organizational business units (e.g., Engineering, R&D, Data Science) to enforce organizational hierarchy and cross-departmental reuse metrics.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• name (CharField, Unique, max_length=100) — Department title\n"
            "• code (CharField, Unique, max_length=20) — Short departmental identifier\n"
            "• created_at (DateTimeField, Auto-add) — Timestamp of creation"
        ],
        [
            "accounts_team\n(Team)",
            "Purpose: Groups developers and managers into specialized engineering squads within a department, facilitating squad-level duplicate alerts and collaborative component sharing.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• name (CharField, max_length=100) — Team squad title\n"
            "• department_id (ForeignKey -> accounts_department, On-Delete: CASCADE)\n"
            "• created_at (DateTimeField, Auto-add) — Timestamp of creation"
        ],
        [
            "accounts_user\n(User)",
            "Purpose: Centralized user identity table enforcing Role-Based Access Control (RBAC) across developers, engineering managers, and platform administrators.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• email (EmailField, Unique, Indexed) — Primary authentication identifier\n"
            "• password (CharField, Hashed) — Encrypted user credentials\n"
            "• first_name (CharField, max_length=150) — Given name\n"
            "• last_name (CharField, max_length=150) — Family name\n"
            "• role (CharField, Choices: 'developer', 'manager', 'admin') — Authorization role\n"
            "• department_id (ForeignKey -> accounts_department, Nullable, On-Delete: SET_NULL)\n"
            "• team_id (ForeignKey -> accounts_team, Nullable, On-Delete: SET_NULL)\n"
            "• avatar (CharField, Nullable) — Profile avatar URL\n"
            "• phone (CharField, Nullable) — Contact number\n"
            "• is_active (BooleanField, Default: True) — Account status flag\n"
            "• date_joined (DateTimeField, Auto-add) — Account creation timestamp"
        ],
        [
            "projects_project\n(Project)",
            "Purpose: Stores comprehensive project proposal specifications, architectural narratives, problem statements, and extracted multi-category technology stacks for vectorization.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• title (CharField, max_length=255, Indexed) — Proposal title\n"
            "• description (TextField) — Architectural summary and overview\n"
            "• problem_statement (TextField, Blank) — Target problem addressed\n"
            "• objectives (TextField, Blank) — Functional goals and milestones\n"
            "• programming_languages (JSONField) — List of detected languages\n"
            "• frameworks (JSONField) — List of software frameworks\n"
            "• database_tech (JSONField) — List of database technologies\n"
            "• apis_used (JSONField) — Third-party and cloud APIs\n"
            "• ai_ml_tech (JSONField) — AI, NLP, and ML libraries\n"
            "• status (CharField, Choices: 'draft', 'active', 'completed', 'archived')\n"
            "• github_url (URLField, Nullable) — Repository version control link\n"
            "• documentation_url (URLField, Nullable) — PRD / Confluence link\n"
            "• author_id (ForeignKey -> accounts_user, On-Delete: CASCADE) — Submitter\n"
            "• team_id (ForeignKey -> accounts_team, Nullable, On-Delete: SET_NULL)\n"
            "• department_id (ForeignKey -> accounts_department, Nullable, On-Delete: SET_NULL)\n"
            "• created_at (DateTimeField, Auto-add) — Initial submission timestamp\n"
            "• updated_at (DateTimeField, Auto-now) — Last modification timestamp"
        ],
        [
            "projects_projectdocument\n(ProjectDocument)",
            "Purpose: Tracks binary PRD and architecture specification files (PDF, DOCX, TXT) uploaded for 3-layer automated document ingestion.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• project_id (ForeignKey -> projects_project, On-Delete: CASCADE)\n"
            "• file (FileField, upload_to='project_docs/') — Path to uploaded document\n"
            "• file_name (CharField, max_length=255) — Original file name\n"
            "• file_size (IntegerField) — Document file size in bytes\n"
            "• uploaded_at (DateTimeField, Auto-add) — Upload timestamp"
        ],
        [
            "projects_projectsourcecode\n(ProjectSourceCode)",
            "Purpose: Stores individual source code files unpacked from uploaded repository ZIP archives or Git repositories for AST structural parsing.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• project_id (ForeignKey -> projects_project, On-Delete: CASCADE)\n"
            "• file_path (CharField, max_length=500) — Relative repository file path\n"
            "• language (CharField, max_length=50) — Programming language (e.g., Python, JS)\n"
            "• content (TextField) — Raw source code text\n"
            "• line_count (IntegerField) — Total lines of code in file\n"
            "• file_size (IntegerField) — File size in bytes\n"
            "• uploaded_at (DateTimeField, Auto-add) — Upload timestamp"
        ],
        [
            "projects_codesegment\n(CodeSegment)",
            "Purpose: Stores discrete, granular code units (functions, classes, API routes) extracted via Abstract Syntax Tree (AST) analysis for cross-modal vector indexing in faiss_code_index.bin.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• project_id (ForeignKey -> projects_project, On-Delete: CASCADE)\n"
            "• source_file_id (ForeignKey -> projects_projectsourcecode, Nullable, On-Delete: CASCADE)\n"
            "• file_path (CharField, max_length=500) — Source file location\n"
            "• name (CharField, max_length=255, Indexed) — Function or class identifier\n"
            "• segment_type (CharField, Choices: 'function', 'class', 'endpoint', 'general')\n"
            "• signature (CharField, max_length=500, Blank) — Function parameter signature\n"
            "• docstring (TextField, Blank) — Extracted docstring / documentation\n"
            "• code_content (TextField) — Executable code block text\n"
            "• start_line (IntegerField) — Beginning line number in source file\n"
            "• end_line (IntegerField) — Ending line number in source file\n"
            "• created_at (DateTimeField, Auto-add) — Indexing timestamp"
        ],
        [
            "similarity_similarityresult\n(SimilarityResult)",
            "Purpose: Records pairwise similarity comparisons generated by the FAISS k-NN vector engine and Jaccard overlap matcher, persisting similarity percentages and RAG explanations.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• source_project_id (ForeignKey -> projects_project, On-Delete: CASCADE) — Evaluated project\n"
            "• similar_project_id (ForeignKey -> projects_project, On-Delete: CASCADE) — Matched historical project\n"
            "• similarity_score (IntegerField, Range: 0-100) — Normalized composite similarity percentage\n"
            "• similarity_level (CharField, Choices: 'low', 'partial', 'medium', 'high') — Risk tier\n"
            "• matched_technologies (JSONField) — Shared technologies identified\n"
            "• matched_concepts (JSONField) — Overlapping architectural concepts\n"
            "• llm_explanation (TextField) — Generated architectural overlap explanation\n"
            "• created_at (DateTimeField, Auto-add) — Scan execution timestamp"
        ],
        [
            "approvals_recommendation\n(Recommendation)",
            "Purpose: Represents an actionable recommendation generated when similarity exceeds the 50% threshold, proposing specific components, services, or APIs to reuse.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• similarity_result_id (ForeignKey -> similarity_similarityresult, On-Delete: CASCADE)\n"
            "• title (CharField, max_length=255) — Recommendation title\n"
            "• category (CharField, Choices: 'code', 'api', 'database', 'ui', 'docs', 'expertise')\n"
            "• description (TextField) — Technical details of recommended components\n"
            "• evidence (TextField, Blank) — Supporting overlap evidence and file references\n"
            "• status (CharField, Choices: 'pending', 'approved', 'rejected', 'implemented')\n"
            "• created_at (DateTimeField, Auto-add) — Generation timestamp"
        ],
        [
            "approvals_costsavings\n(CostSavings)",
            "Purpose: Quantifies the tangible financial and labor ROI resulting from component reuse, calculating engineering hours saved multiplied by hourly billing rates.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• hours_saved (IntegerField, Default: 160) — Estimated engineering hours conserved\n"
            "• hourly_rate (IntegerField, Default: 1600) — Standard billing rate in INR per hour\n"
            "• cost_saved (BigIntegerField) — Net financial savings in INR (hours × rate)"
        ],
        [
            "approvals_approval\n(Approval)",
            "Purpose: Captures the formal managerial governance decision on a reuse recommendation, linking the reviewer, audit notes, and credited cost savings.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• recommendation_id (OneToOneField -> approvals_recommendation, On-Delete: CASCADE)\n"
            "• reviewer_id (ForeignKey -> accounts_user, On-Delete: CASCADE) — Approving manager\n"
            "• notes (TextField, Blank) — Managerial review notes / instructions\n"
            "• savings_id (OneToOneField -> approvals_costsavings, Nullable, On-Delete: SET_NULL)\n"
            "• reviewed_at (DateTimeField, Auto-add) — Approval decision timestamp"
        ],
        [
            "core_activitylog\n(ActivityLog)",
            "Purpose: Provides an immutable, system-wide audit trail recording user logins, proposal ingestions, similarity scans, and managerial approvals for enterprise compliance.\n\n"
            "Fields:\n"
            "• id (BigAutoField, Primary Key, Auto Increment)\n"
            "• user_id (ForeignKey -> accounts_user, Nullable, On-Delete: SET_NULL) — Triggering actor\n"
            "• action (CharField, max_length=100) — Event action code (e.g., 'PROJECT_SUBMIT', 'REUSE_APPROVE')\n"
            "• details (TextField) — Contextual metadata, affected entities, and parameters\n"
            "• created_at (DateTimeField, Auto-add) — Immutable log timestamp"
        ]
    ]

    # Add Table
    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "0B4F8A")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for run in p.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(10)
            run.font.name = 'Calibri'

    # Data Rows
    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F8FAFC" if r_idx % 2 == 0 else "FFFFFF"
        for c_idx, cell_value in enumerate(row_data):
            row_cells[c_idx].text = str(cell_value)
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=90, bottom=90, left=140, right=140)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.size = Pt(9.5)
                run.font.name = 'Calibri'
                if c_idx == 0:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(11, 79, 138)

    # Set column widths: Col 0 = 2.2 inches, Col 1 = 4.3 inches
    col_widths = [2.2, 4.3]
    for row in table.rows:
        for i, w in enumerate(col_widths):
            row.cells[i].width = Inches(w)

    doc.save("DupliSense_Database_Tables_2Column.docx")
    print("Saved DupliSense_Database_Tables_2Column.docx successfully!")

if __name__ == "__main__":
    create_2column_db_report()
