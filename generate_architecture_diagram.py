"""
DupliSense AI — High Resolution Architecture Diagram Generator
Generates:
  1. duplisense_architecture_diagram.svg
  2. duplisense_architecture_diagram.html (interactive viewer with 1-click PNG/SVG export)
"""

import os

SVG_CONTENT = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 980" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <!-- Drop Shadows -->
    <filter id="cardShadow" x="-4%" y="-3%" width="108%" height="108%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.08" />
    </filter>
    <filter id="glowShadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#0284c7" flood-opacity="0.15" />
    </filter>

    <!-- Arrow Markers -->
    <marker id="arrowBlue" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M 0 1 L 6 4 L 0 7 Z" fill="#0284c7" />
    </marker>
    <marker id="arrowOrange" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M 0 1 L 6 4 L 0 7 Z" fill="#ea580c" />
    </marker>
    <marker id="arrowSlate" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M 0 1 L 6 4 L 0 7 Z" fill="#475569" />
    </marker>
    <marker id="arrowDarkBlue" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M 0 1 L 6 4 L 0 7 Z" fill="#0369a1" />
    </marker>
    <marker id="arrowGreen" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M 0 1 L 6 4 L 0 7 Z" fill="#16a34a" />
    </marker>

    <!-- Linear Gradients -->
    <linearGradient id="headerBlue" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0b4f8a" />
      <stop offset="100%" stop-color="#0369a1" />
    </linearGradient>
    <linearGradient id="headerNavy" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0f3b6c" />
      <stop offset="100%" stop-color="#0b4f8a" />
    </linearGradient>
    <linearGradient id="aiHeader" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ea580c" />
      <stop offset="100%" stop-color="#f59e0b" />
    </linearGradient>
  </defs>

  <!-- Canvas Outer Border -->
  <rect x="15" y="15" width="1570" height="950" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5" />

  <!-- ========================================================================= -->
  <!-- COLUMN 1: USER / FRONTEND LAYER (Width ~280px)                            -->
  <!-- ========================================================================= -->
  <g transform="translate(35, 35)">
    <!-- Column Frame -->
    <rect x="0" y="0" width="280" height="910" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.8" />
    <!-- Header -->
    <path d="M 0 10 Q 0 0 10 0 L 270 0 Q 280 0 280 10 L 280 46 L 0 46 Z" fill="url(#headerBlue)" />
    <text x="140" y="29" fill="#ffffff" font-size="16" font-weight="700" text-anchor="middle" letter-spacing="0.5">User / Frontend Layer</text>
    <text x="140" y="42" fill="#bae6fd" font-size="10.5" font-weight="500" text-anchor="middle">React 19 • Vite • Recharts • Modern CSS</text>

    <!-- Card 1: Developer Portal -->
    <g transform="translate(15, 65)">
      <rect x="0" y="0" width="250" height="235" rx="8" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="1.5" filter="url(#cardShadow)" />
      <!-- Icon Circle & Header -->
      <rect x="0" y="0" width="250" height="42" rx="8" fill="#e0f2fe" />
      <circle cx="30" cy="21" r="14" fill="#0284c7" />
      <!-- User Icon -->
      <path d="M 25 26 C 25 23 27 21 30 21 C 33 21 35 23 35 26 Z M 30 18 C 28.5 18 27.5 17 27.5 15.5 C 27.5 14 28.5 13 30 13 C 31.5 13 32.5 14 32.5 15.5 C 32.5 17 31.5 18 30 18 Z" fill="#ffffff" />
      <text x="52" y="22" fill="#0369a1" font-size="13" font-weight="700">Developer Portal</text>
      <text x="52" y="34" fill="#0284c7" font-size="9.5" font-weight="600">Proposal &amp; Code Ingestion</text>

      <!-- Bullet Items -->
      <circle cx="18" cy="62" r="3" fill="#0284c7" />
      <text x="28" y="66" fill="#1e293b" font-size="11" font-weight="600">Submit Project Proposals</text>

      <circle cx="18" cy="88" r="3" fill="#0284c7" />
      <text x="28" y="92" fill="#1e293b" font-size="11">Upload PDF / DOCX / TXT PRDs</text>

      <circle cx="18" cy="114" r="3" fill="#0284c7" />
      <text x="28" y="118" fill="#1e293b" font-size="11">Upload Source Code (ZIP/Repos)</text>

      <circle cx="18" cy="140" r="3" fill="#0284c7" />
      <text x="28" y="144" fill="#1e293b" font-size="11">Real-Time Similarity Scanning</text>

      <circle cx="18" cy="166" r="3" fill="#0284c7" />
      <text x="28" y="170" fill="#1e293b" font-size="11">Cross-Modal Doc vs Code Check</text>

      <circle cx="18" cy="192" r="3" fill="#0284c7" />
      <text x="28" y="196" fill="#1e293b" font-size="11">View Duplicate Flags &amp; Reuses</text>

      <!-- Badge bottom -->
      <rect x="15" y="208" width="220" height="18" rx="4" fill="#0284c7" fill-opacity="0.1" />
      <text x="125" y="220" fill="#0369a1" font-size="9.5" font-weight="600" text-anchor="middle">RBAC: Role = developer</text>
    </g>

    <!-- Card 2: Engineering Manager Portal -->
    <g transform="translate(15, 320)">
      <rect x="0" y="0" width="250" height="235" rx="8" fill="#fff7ed" stroke="#fdba74" stroke-width="1.5" filter="url(#cardShadow)" />
      <!-- Icon Circle & Header -->
      <rect x="0" y="0" width="250" height="42" rx="8" fill="#ffedd5" />
      <circle cx="30" cy="21" r="14" fill="#ea580c" />
      <!-- Manager / Badge Icon -->
      <path d="M 24 25 C 24 22 27 20.5 30 20.5 C 33 20.5 36 22 36 25 Z M 30 18 C 28.5 18 27.5 16.8 27.5 15.3 C 27.5 13.8 28.5 12.5 30 12.5 C 31.5 12.5 32.5 13.8 32.5 15.3 C 32.5 16.8 31.5 18 30 18 Z" fill="#ffffff" />
      <text x="52" y="22" fill="#c2410c" font-size="13" font-weight="700">Manager Review Portal</text>
      <text x="52" y="34" fill="#ea580c" font-size="9.5" font-weight="600">Governance &amp; Reuse Approvals</text>

      <!-- Bullet Items -->
      <circle cx="18" cy="62" r="3" fill="#ea580c" />
      <text x="28" y="66" fill="#1e293b" font-size="11" font-weight="600">Review Reuse Recommendations</text>

      <circle cx="18" cy="88" r="3" fill="#ea580c" />
      <text x="28" y="92" fill="#1e293b" font-size="11">Approve / Reject Component Reuse</text>

      <circle cx="18" cy="114" r="3" fill="#ea580c" />
      <text x="28" y="118" fill="#1e293b" font-size="11">Track ROI &amp; Eng Hours Saved</text>

      <circle cx="18" cy="140" r="3" fill="#ea580c" />
      <text x="28" y="144" fill="#1e293b" font-size="11">Inspect Redundant Architecture</text>

      <circle cx="18" cy="166" r="3" fill="#ea580c" />
      <text x="28" y="170" fill="#1e293b" font-size="11">Download Approved Asset Bundles</text>

      <circle cx="18" cy="192" r="3" fill="#ea580c" />
      <text x="28" y="196" fill="#1e293b" font-size="11">Department Velocity Analytics</text>

      <!-- Badge bottom -->
      <rect x="15" y="208" width="220" height="18" rx="4" fill="#ea580c" fill-opacity="0.1" />
      <text x="125" y="220" fill="#c2410c" font-size="9.5" font-weight="600" text-anchor="middle">RBAC: Role = manager</text>
    </g>

    <!-- Card 3: Admin & Governance Portal -->
    <g transform="translate(15, 575)">
      <rect x="0" y="0" width="250" height="235" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5" filter="url(#cardShadow)" />
      <!-- Icon Circle & Header -->
      <rect x="0" y="0" width="250" height="42" rx="8" fill="#f1f5f9" />
      <circle cx="30" cy="21" r="14" fill="#475569" />
      <!-- Cog / Admin Icon -->
      <path d="M 26 21 L 28 19 L 28 17 L 30 15 L 32 17 L 32 19 L 34 21 L 32 23 L 32 25 L 30 27 L 28 25 L 28 23 Z" fill="#ffffff" />
      <text x="52" y="22" fill="#334155" font-size="13" font-weight="700">Admin Control Center</text>
      <text x="52" y="34" fill="#475569" font-size="9.5" font-weight="600">Enterprise System Governance</text>

      <!-- Bullet Items -->
      <circle cx="18" cy="62" r="3" fill="#475569" />
      <text x="28" y="66" fill="#1e293b" font-size="11" font-weight="600">Manage Departments &amp; Teams</text>

      <circle cx="18" cy="88" r="3" fill="#475569" />
      <text x="28" y="92" fill="#1e293b" font-size="11">User Provisioning &amp; Permissions</text>

      <circle cx="18" cy="114" r="3" fill="#475569" />
      <text x="28" y="118" fill="#1e293b" font-size="11">Immutable Audit Trails &amp; Logs</text>

      <circle cx="18" cy="140" r="3" fill="#475569" />
      <text x="28" y="144" fill="#1e293b" font-size="11">FAISS Index Health &amp; Re-indexing</text>

      <circle cx="18" cy="166" r="3" fill="#475569" />
      <text x="28" y="170" fill="#1e293b" font-size="11">Similarity Threshold Calibration</text>

      <circle cx="18" cy="192" r="3" fill="#475569" />
      <text x="28" y="196" fill="#1e293b" font-size="11">Organization-Wide Savings KPI</text>

      <!-- Badge bottom -->
      <rect x="15" y="208" width="220" height="18" rx="4" fill="#475569" fill-opacity="0.1" />
      <text x="125" y="220" fill="#334155" font-size="9.5" font-weight="600" text-anchor="middle">RBAC: Role = admin</text>
    </g>

    <!-- Client Footnote -->
    <rect x="15" y="830" width="250" height="65" rx="6" fill="#ffffff" stroke="#e2e8f0" />
    <text x="25" y="850" fill="#0369a1" font-size="10" font-weight="700">CLIENT COMMUNICATION</text>
    <text x="25" y="866" fill="#64748b" font-size="9.5">• Axios REST Client Layer (api.js)</text>
    <text x="25" y="880" fill="#64748b" font-size="9.5">• Strict Real Data • Multipart Upload</text>
  </g>

  <!-- ========================================================================= -->
  <!-- COLUMN 2: BACKEND SERVER / CORE ENGINE (Width ~850px)                     -->
  <!-- ========================================================================= -->
  <g transform="translate(350, 35)">
    <!-- Column Frame -->
    <rect x="0" y="0" width="850" height="910" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" />
    <!-- Header -->
    <path d="M 0 10 Q 0 0 10 0 L 840 0 Q 850 0 850 10 L 850 46 L 0 46 Z" fill="url(#headerNavy)" />
    <text x="425" y="29" fill="#ffffff" font-size="17" font-weight="700" text-anchor="middle" letter-spacing="0.5">DupliSense AI Backend Application Server</text>
    <text x="425" y="42" fill="#bae6fd" font-size="10.5" font-weight="500" text-anchor="middle">Python 3.10+ • Django 5 • Django REST Framework (DRF) • Gunicorn WSGI</text>

    <!-- ===================================================================== -->
    <!-- SUB-LAYER 1: API / APPLICATION LAYER (Top Sub-panel)                  -->
    <!-- ===================================================================== -->
    <g transform="translate(15, 58)">
      <rect x="0" y="0" width="820" height="95" rx="8" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.4" />
      <text x="410" y="18" fill="#0369a1" font-size="12.5" font-weight="700" text-anchor="middle" letter-spacing="0.5">REST API / APPLICATION SERVICE LAYER (Django DRF)</text>

      <!-- 5 Service Modules -->
      <!-- Service 1 -->
      <g transform="translate(15, 26)">
        <rect x="0" y="0" width="145" height="58" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2" filter="url(#cardShadow)" />
        <text x="72" y="20" fill="#0369a1" font-size="11" font-weight="700" text-anchor="middle">Authentication</text>
        <text x="72" y="34" fill="#64748b" font-size="9" text-anchor="middle">Session / JWT &amp; RBAC</text>
        <text x="72" y="47" fill="#0284c7" font-size="8.5" font-weight="600" text-anchor="middle">/api/auth/*</text>
      </g>

      <!-- Service 2 -->
      <g transform="translate(175, 26)">
        <rect x="0" y="0" width="145" height="58" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2" filter="url(#cardShadow)" />
        <text x="72" y="20" fill="#0369a1" font-size="11" font-weight="700" text-anchor="middle">Project Ingestion</text>
        <text x="72" y="34" fill="#64748b" font-size="9" text-anchor="middle">Doc &amp; Code Management</text>
        <text x="72" y="47" fill="#0284c7" font-size="8.5" font-weight="600" text-anchor="middle">/api/projects/*</text>
      </g>

      <!-- Service 3 -->
      <g transform="translate(335, 26)">
        <rect x="0" y="0" width="150" height="58" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2" filter="url(#cardShadow)" />
        <text x="75" y="20" fill="#0369a1" font-size="11" font-weight="700" text-anchor="middle">Similarity Engine</text>
        <text x="75" y="34" fill="#64748b" font-size="9" text-anchor="middle">FAISS k-NN Scan Driver</text>
        <text x="75" y="47" fill="#0284c7" font-size="8.5" font-weight="600" text-anchor="middle">/api/similarity/*</text>
      </g>

      <!-- Service 4 -->
      <g transform="translate(500, 26)">
        <rect x="0" y="0" width="150" height="58" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2" filter="url(#cardShadow)" />
        <text x="75" y="20" fill="#0369a1" font-size="11" font-weight="700" text-anchor="middle">Reuse &amp; Approvals</text>
        <text x="75" y="34" fill="#64748b" font-size="9" text-anchor="middle">Manager Decision Flow</text>
        <text x="75" y="47" fill="#0284c7" font-size="8.5" font-weight="600" text-anchor="middle">/api/approvals/*</text>
      </g>

      <!-- Service 5 -->
      <g transform="translate(665, 26)">
        <rect x="0" y="0" width="140" height="58" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2" filter="url(#cardShadow)" />
        <text x="70" y="20" fill="#0369a1" font-size="11" font-weight="700" text-anchor="middle">Analytics &amp; ROI</text>
        <text x="70" y="34" fill="#64748b" font-size="9" text-anchor="middle">Cost &amp; Hours Estimator</text>
        <text x="70" y="47" fill="#0284c7" font-size="8.5" font-weight="600" text-anchor="middle">/api/analytics/*</text>
      </g>
    </g>

    <!-- ===================================================================== -->
    <!-- SUB-LAYER 2: AGENTIC AI REASONING & INGESTION LAYER (Orange Box)      -->
    <!-- ===================================================================== -->
    <g transform="translate(15, 165)">
      <!-- Orange Container -->
      <rect x="0" y="0" width="820" height="425" rx="8" fill="#fffbf5" stroke="#fed7aa" stroke-width="1.8" />
      <text x="410" y="22" fill="#c2410c" font-size="14" font-weight="800" text-anchor="middle" letter-spacing="0.6">DupliSense AI Multi-Stage Reasoning &amp; Extraction Engine</text>

      <!-- Sub-panel A: Input Modalities -->
      <g transform="translate(15, 36)">
        <rect x="0" y="0" width="170" height="155" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" filter="url(#cardShadow)" />
        <rect x="0" y="0" width="170" height="28" rx="6" fill="#f1f5f9" />
        <text x="85" y="19" fill="#334155" font-size="11" font-weight="700" text-anchor="middle">Input Modalities</text>

        <!-- Modality 1: Proposal Doc -->
        <rect x="10" y="38" width="150" height="48" rx="4" fill="#f8fafc" stroke="#e2e8f0" />
        <text x="20" y="55" fill="#0369a1" font-size="10.5" font-weight="700">Project Proposal</text>
        <text x="20" y="69" fill="#64748b" font-size="9">• PDF, DOCX, or TXT</text>
        <text x="20" y="80" fill="#64748b" font-size="9">• PRDs &amp; Architecture Specs</text>

        <!-- Modality 2: Source Code -->
        <rect x="10" y="94" width="150" height="50" rx="4" fill="#f8fafc" stroke="#e2e8f0" />
        <text x="20" y="111" fill="#7c3aed" font-size="10.5" font-weight="700">Codebase Archive</text>
        <text x="20" y="125" fill="#64748b" font-size="9">• ZIP Upload / Git URL</text>
        <text x="20" y="137" fill="#64748b" font-size="9">• Python, JS, TS, Java, Go</text>
      </g>

      <!-- Arrow from Input Modalities to Extraction Engine -->
      <line x1="185" y1="113" x2="215" y2="113" stroke="#0284c7" stroke-width="2" marker-end="url(#arrowBlue)" />

      <!-- Sub-panel B: Multi-Layer Extraction & AST Engine -->
      <g transform="translate(220, 36)">
        <rect x="0" y="0" width="370" height="155" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.3" filter="url(#cardShadow)" />
        <rect x="0" y="0" width="370" height="28" rx="6" fill="#ffedd5" />
        <text x="185" y="19" fill="#c2410c" font-size="11.5" font-weight="700" text-anchor="middle">3-Layer Ingestion &amp; AST Code Segmenter</text>

        <!-- Layer 1 -->
        <rect x="10" y="36" width="170" height="50" rx="4" fill="#fff7ed" stroke="#fed7aa" />
        <text x="16" y="52" fill="#9a3412" font-size="10" font-weight="700">Layer 1: Text Extractor</text>
        <text x="16" y="65" fill="#64748b" font-size="8.5">• Layout-Aware pdfplumber</text>
        <text x="16" y="77" fill="#64748b" font-size="8.5">• python-docx Style Parser</text>

        <!-- Layer 2 -->
        <rect x="190" y="36" width="170" height="50" rx="4" fill="#fff7ed" stroke="#fed7aa" />
        <text x="196" y="52" fill="#9a3412" font-size="10" font-weight="700">Layer 2: Regex Parser</text>
        <text x="196" y="65" fill="#64748b" font-size="8.5">• Rule-Based IE (RBIE)</text>
        <text x="196" y="77" fill="#64748b" font-size="8.5">• Section &amp; Heading Extractor</text>

        <!-- Layer 3 -->
        <rect x="10" y="94" width="170" height="50" rx="4" fill="#fff7ed" stroke="#fed7aa" />
        <text x="16" y="110" fill="#9a3412" font-size="10" font-weight="700">Layer 3: Aho-Corasick</text>
        <text x="16" y="123" fill="#64748b" font-size="8.5">• 200+ Tech Dictionary Trie</text>
        <text x="16" y="135" fill="#64748b" font-size="8.5">• TF-IDF Paragraph Scorer</text>

        <!-- Code AST Parser -->
        <rect x="190" y="94" width="170" height="50" rx="4" fill="#f5f3ff" stroke="#ddd6fe" />
        <text x="196" y="110" fill="#6d28d9" font-size="10" font-weight="700">AST Code Segmenter</text>
        <text x="196" y="123" fill="#64748b" font-size="8.5">• Python ast (funcs/classes)</text>
        <text x="196" y="135" fill="#64748b" font-size="8.5">• Regex Lexer (JS/TS/Go/Java)</text>
      </g>

      <!-- Arrow from Extraction Engine to Intermediate Results -->
      <line x1="590" y1="113" x2="620" y2="113" stroke="#ea580c" stroke-width="2" marker-end="url(#arrowOrange)" />

      <!-- Sub-panel C: Intermediate Extracted Specifications -->
      <g transform="translate(625, 36)">
        <rect x="0" y="0" width="180" height="155" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.3" filter="url(#cardShadow)" />
        <rect x="0" y="0" width="180" height="28" rx="6" fill="#dcfce7" />
        <text x="90" y="19" fill="#15803d" font-size="11" font-weight="700" text-anchor="middle">Extraction Outputs</text>

        <rect x="8" y="36" width="164" height="34" rx="4" fill="#f0fdf4" stroke="#bbf7d0" />
        <text x="14" y="50" fill="#166534" font-size="9.5" font-weight="700">✓ Architecture Specs</text>
        <text x="14" y="62" fill="#64748b" font-size="8.5">Title, Problem, Objectives</text>

        <rect x="8" y="74" width="164" height="34" rx="4" fill="#f0fdf4" stroke="#bbf7d0" />
        <text x="14" y="88" fill="#166534" font-size="9.5" font-weight="700">✓ Normalized Techs</text>
        <text x="14" y="100" fill="#64748b" font-size="8.5">Languages, DB, APIs, AI/ML</text>

        <rect x="8" y="112" width="164" height="34" rx="4" fill="#f0fdf4" stroke="#bbf7d0" />
        <text x="14" y="126" fill="#166534" font-size="9.5" font-weight="700">✓ Code Segment Tokens</text>
        <text x="14" y="138" fill="#64748b" font-size="8.5">Signatures, Docs, Line Nos</text>
      </g>

      <!-- Downward Arrow to Sequential Pipeline -->
      <line x1="410" y1="195" x2="410" y2="225" stroke="#ea580c" stroke-width="2.2" marker-end="url(#arrowOrange)" />
      <text x="420" y="214" fill="#ea580c" font-size="9.5" font-weight="700">Feed to Vector Pipeline</text>

      <!-- Sub-panel D: Sequential / Hybrid Similarity Engine -->
      <g transform="translate(15, 228)">
        <rect x="0" y="0" width="790" height="105" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.3" filter="url(#cardShadow)" />
        <rect x="0" y="0" width="790" height="24" rx="6" fill="#ffedd5" />
        <text x="395" y="17" fill="#c2410c" font-size="11.5" font-weight="800" text-anchor="middle" letter-spacing="0.4">Sequential &amp; Cross-Modal Similarity Matching Pipeline</text>

        <!-- 5 Sequential Pipeline Stages -->
        <!-- Stage 1 -->
        <g transform="translate(10, 32)">
          <rect x="0" y="0" width="138" height="62" rx="5" fill="#f8fafc" stroke="#cbd5e1" />
          <text x="69" y="18" fill="#0f172a" font-size="10" font-weight="700" text-anchor="middle">1. TF-IDF Embedder</text>
          <text x="69" y="32" fill="#64748b" font-size="8.5" text-anchor="middle">N-Gram (1-3) Features</text>
          <text x="69" y="44" fill="#64748b" font-size="8.5" text-anchor="middle">Sublinear Term Freq</text>
          <text x="69" y="55" fill="#0284c7" font-size="8" font-weight="600" text-anchor="middle">512-Dim Dense Vector</text>
        </g>
        <line x1="148" y1="63" x2="162" y2="63" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arrowBlue)" />

        <!-- Stage 2 -->
        <g transform="translate(164, 32)">
          <rect x="0" y="0" width="144" height="62" rx="5" fill="#eff6ff" stroke="#93c5fd" />
          <text x="72" y="18" fill="#1e40af" font-size="10" font-weight="700" text-anchor="middle">2. FAISS k-NN Index</text>
          <text x="72" y="32" fill="#64748b" font-size="8.5" text-anchor="middle">IndexFlatIP Inner Product</text>
          <text x="72" y="44" fill="#64748b" font-size="8.5" text-anchor="middle">L2-Normalized Cosine</text>
          <text x="72" y="55" fill="#0284c7" font-size="8" font-weight="600" text-anchor="middle">&lt; 1ms Retrieval Latency</text>
        </g>
        <line x1="308" y1="63" x2="322" y2="63" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arrowBlue)" />

        <!-- Stage 3 -->
        <g transform="translate(324, 32)">
          <rect x="0" y="0" width="144" height="62" rx="5" fill="#f8fafc" stroke="#cbd5e1" />
          <text x="72" y="18" fill="#0f172a" font-size="10" font-weight="700" text-anchor="middle">3. Jaccard &amp; Domain</text>
          <text x="72" y="32" fill="#64748b" font-size="8.5" text-anchor="middle">Tech Stack Set Overlap</text>
          <text x="72" y="44" fill="#64748b" font-size="8.5" text-anchor="middle">Concept Overlap Ratio</text>
          <text x="72" y="55" fill="#0284c7" font-size="8" font-weight="600" text-anchor="middle">Disjoint Domain Filter</text>
        </g>
        <line x1="468" y1="63" x2="482" y2="63" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arrowBlue)" />

        <!-- Stage 4 -->
        <g transform="translate(484, 32)">
          <rect x="0" y="0" width="144" height="62" rx="5" fill="#f5f3ff" stroke="#c4b5fd" />
          <text x="72" y="18" fill="#6d28d9" font-size="10" font-weight="700" text-anchor="middle">4. Code Verifier</text>
          <text x="72" y="32" fill="#64748b" font-size="8.5" text-anchor="middle">Cross-Modal Doc-to-AST</text>
          <text x="72" y="44" fill="#64748b" font-size="8.5" text-anchor="middle">FAISS Code Vector Index</text>
          <text x="72" y="55" fill="#7c3aed" font-size="8" font-weight="600" text-anchor="middle">Function Overlap Check</text>
        </g>
        <line x1="628" y1="63" x2="642" y2="63" stroke="#0284c7" stroke-width="1.8" marker-end="url(#arrowBlue)" />

        <!-- Stage 5 -->
        <g transform="translate(644, 32)">
          <rect x="0" y="0" width="136" height="62" rx="5" fill="#f0fdf4" stroke="#86efac" />
          <text x="68" y="18" fill="#166534" font-size="10" font-weight="700" text-anchor="middle">5. ROI &amp; Savings</text>
          <text x="68" y="32" fill="#64748b" font-size="8.5" text-anchor="middle">Eng Hours Saved Formula</text>
          <text x="68" y="44" fill="#64748b" font-size="8.5" text-anchor="middle">Cost Savings Estimator</text>
          <text x="68" y="55" fill="#16a34a" font-size="8" font-weight="600" text-anchor="middle">Recommendation Gen</text>
        </g>
      </g>

      <!-- Downward Arrow from Sequential Pipeline to Decision Engine -->
      <line x1="410" y1="337" x2="410" y2="352" stroke="#ea580c" stroke-width="2.2" marker-end="url(#arrowOrange)" />

      <!-- Sub-panel E: Decision Engine / Similarity Disposition -->
      <g transform="translate(15, 354)">
        <rect x="0" y="0" width="790" height="62" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.3" filter="url(#cardShadow)" />
        <text x="80" y="24" fill="#334155" font-size="11" font-weight="800">Final Similarity</text>
        <text x="80" y="38" fill="#64748b" font-size="9.5">Disposition</text>
        <text x="80" y="50" fill="#64748b" font-size="9.5">&amp; Classification</text>

        <!-- Status 1: Approved / Original -->
        <rect x="180" y="10" width="180" height="42" rx="5" fill="#dcfce7" stroke="#86efac" stroke-width="1.2" />
        <text x="270" y="27" fill="#166534" font-size="11" font-weight="800" text-anchor="middle">ORIGINAL PROJECT</text>
        <text x="270" y="42" fill="#15803d" font-size="9.5" text-anchor="middle">Score &lt; 50% • No Overlap</text>

        <!-- Status 2: Reuse Candidate -->
        <rect x="380" y="10" width="200" height="42" rx="5" fill="#fef3c7" stroke="#fde047" stroke-width="1.2" />
        <text x="480" y="27" fill="#b45309" font-size="11" font-weight="800" text-anchor="middle">REUSE CANDIDATE</text>
        <text x="480" y="42" fill="#d97706" font-size="9.5" text-anchor="middle">50% – 74% • Recommend Modules</text>

        <!-- Status 3: Duplicate Flagged -->
        <rect x="600" y="10" width="180" height="42" rx="5" fill="#fee2e2" stroke="#fca5a5" stroke-width="1.2" />
        <text x="690" y="27" fill="#b91c1c" font-size="11" font-weight="800" text-anchor="middle">DUPLICATE ALERT</text>
        <text x="690" y="42" fill="#dc2626" font-size="9.5" text-anchor="middle">Score ≥ 75% • Redundant Work</text>
      </g>
    </g>

    <!-- ===================================================================== -->
    <!-- SUB-LAYER 3: HUMAN GOVERNANCE & REUSE WORKFLOW (Bottom)              -->
    <!-- ===================================================================== -->
    <g transform="translate(15, 600)">
      <rect x="0" y="0" width="820" height="150" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4" />
      <text x="410" y="20" fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle">HUMAN-IN-THE-LOOP COMPONENT REUSE &amp; AUDIT WORKFLOW</text>

      <!-- Manager Box -->
      <g transform="translate(20, 32)">
        <rect x="0" y="0" width="360" height="105" rx="6" fill="#fff7ed" stroke="#fed7aa" stroke-width="1.2" filter="url(#cardShadow)" />
        <circle cx="28" cy="28" r="14" fill="#ea580c" />
        <path d="M 23 32 C 23 29 25 28 28 28 C 31 28 33 29 33 32 Z M 28 25 C 26.5 25 25.5 24 25.5 22.5 C 25.5 21 26.5 20 28 20 C 29.5 20 30.5 21 30.5 22.5 C 30.5 24 29.5 25 28 25 Z" fill="#ffffff" />
        <text x="50" y="25" fill="#c2410c" font-size="12" font-weight="700">Engineering Manager Review</text>
        <text x="50" y="38" fill="#64748b" font-size="9.5">Evaluate DupliSense AI Recommendations</text>

        <text x="20" y="60" fill="#334155" font-size="10">• Side-by-side Architectural Comparison</text>
        <text x="20" y="76" fill="#334155" font-size="10">• View Estimated Hours Saved (80 – 240 hrs)</text>
        <text x="20" y="92" fill="#334155" font-size="10">• Download Extracted Microservice / Code ZIP</text>
        <text x="20" y="108" fill="#334155" font-size="10">• Track Team Velocity &amp; Budget Savings</text>
      </g>

      <!-- Action Buttons & Decision Outcomes -->
      <g transform="translate(400, 32)">
        <rect x="0" y="0" width="400" height="105" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" filter="url(#cardShadow)" />
        <text x="200" y="20" fill="#334155" font-size="11" font-weight="700" text-anchor="middle">Manager Decision &amp; Governance Actions</text>

        <!-- Approve Action -->
        <g transform="translate(15, 32)">
          <rect x="0" y="0" width="115" height="62" rx="4" fill="#dcfce7" stroke="#86efac" />
          <text x="57" y="20" fill="#15803d" font-size="10.5" font-weight="800" text-anchor="middle">APPROVE REUSE</text>
          <text x="57" y="35" fill="#166534" font-size="8.5" text-anchor="middle">Link to Target Repo</text>
          <text x="57" y="48" fill="#166534" font-size="8.5" text-anchor="middle">Credit Cost Savings</text>
        </g>

        <!-- Reject Action -->
        <g transform="translate(142, 32)">
          <rect x="0" y="0" width="115" height="62" rx="4" fill="#fee2e2" stroke="#fca5a5" />
          <text x="57" y="20" fill="#b91c1c" font-size="10.5" font-weight="800" text-anchor="middle">REJECT REUSE</text>
          <text x="57" y="35" fill="#991b1b" font-size="8.5" text-anchor="middle">Requires Custom Dev</text>
          <text x="57" y="48" fill="#991b1b" font-size="8.5" text-anchor="middle">Override AI Warning</text>
        </g>

        <!-- Audit Action -->
        <g transform="translate(270, 32)">
          <rect x="0" y="0" width="115" height="62" rx="4" fill="#eff6ff" stroke="#93c5fd" />
          <text x="57" y="20" fill="#1d4ed8" font-size="10.5" font-weight="800" text-anchor="middle">AUDIT LOGGED</text>
          <text x="57" y="35" fill="#1e40af" font-size="8.5" text-anchor="middle">Immutable Record</text>
          <text x="57" y="48" fill="#1e40af" font-size="8.5" text-anchor="middle">Compliance Trail</text>
        </g>
      </g>
    </g>

    <!-- Connectors inside Application Server -->
    <!-- Decision Disposition down to Manager Review -->
    <path d="M 425 579 L 425 600" stroke="#ea580c" stroke-width="2" marker-end="url(#arrowOrange)" />

    <!-- Technical Specs & Pipeline Footnote -->
    <rect x="15" y="760" width="820" height="60" rx="6" fill="#ffffff" stroke="#e2e8f0" />
    <text x="25" y="780" fill="#0369a1" font-size="10.5" font-weight="700">DUPLISENSE ALGORITHMIC GUARANTEES &amp; OPTIMIZATIONS</text>
    <text x="25" y="796" fill="#64748b" font-size="9.5">• 512-dim Normalized Cosine Space (IndexFlatIP) • O(n) Aho-Corasick Multi-Pattern Trie • Disjoint Domain Isolation Filter</text>
    <text x="25" y="810" fill="#64748b" font-size="9.5">• AST Symbol Traversal (Classes, Functions, Endpoints) • Strict 50% Threshold Gate • Zero Mock Data Policy</text>
  </g>

  <!-- ========================================================================= -->
  <!-- COLUMN 3: DATABASE & VECTOR STORAGE LAYER (Width ~340px)                  -->
  <!-- ========================================================================= -->
  <g transform="translate(1225, 35)">
    <!-- Column Frame -->
    <rect x="0" y="0" width="340" height="910" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.8" />
    <!-- Header -->
    <path d="M 0 10 Q 0 0 10 0 L 330 0 Q 340 0 340 10 L 340 46 L 0 46 Z" fill="url(#headerNavy)" />
    <text x="170" y="29" fill="#ffffff" font-size="16" font-weight="700" text-anchor="middle" letter-spacing="0.5">Database &amp; Vector Store</text>
    <text x="170" y="42" fill="#bae6fd" font-size="10.5" font-weight="500" text-anchor="middle">Relational RDBMS • FAISS Binary Indices • Media</text>

    <!-- Card 1: Relational Database -->
    <g transform="translate(15, 65)">
      <rect x="0" y="0" width="310" height="235" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" filter="url(#cardShadow)" />
      <!-- Header -->
      <rect x="0" y="0" width="310" height="42" rx="8" fill="#f1f5f9" />
      <!-- Database Cylinders Icon -->
      <ellipse cx="30" cy="18" rx="10" ry="4" fill="#0284c7" />
      <path d="M 20 18 L 20 28 A 10 4 0 0 0 40 28 L 40 18 Z" fill="#0284c7" />
      <ellipse cx="30" cy="23" rx="10" ry="3" fill="#38bdf8" />
      <text x="50" y="22" fill="#0f172a" font-size="13" font-weight="700">Relational Database</text>
      <text x="50" y="34" fill="#0284c7" font-size="9.5" font-weight="600">SQLite (Dev) / PostgreSQL (Prod)</text>

      <!-- Table records -->
      <circle cx="20" cy="62" r="3" fill="#0284c7" />
      <text x="30" y="66" fill="#1e293b" font-size="11" font-weight="600">Accounts &amp; RBAC (User, Team, Dept)</text>

      <circle cx="20" cy="88" r="3" fill="#0284c7" />
      <text x="30" y="92" fill="#1e293b" font-size="11">Projects &amp; Metadata (Title, Specs, Techs)</text>

      <circle cx="20" cy="114" r="3" fill="#0284c7" />
      <text x="30" y="118" fill="#1e293b" font-size="11">ProjectSourceCode (Uploaded Repos)</text>

      <circle cx="20" cy="140" r="3" fill="#0284c7" />
      <text x="30" y="144" fill="#1e293b" font-size="11">CodeSegment (AST Funcs, Signatures)</text>

      <circle cx="20" cy="166" r="3" fill="#0284c7" />
      <text x="30" y="170" fill="#1e293b" font-size="11">SimilarityResult (Scores, Explanations)</text>

      <circle cx="20" cy="192" r="3" fill="#0284c7" />
      <text x="30" y="196" fill="#1e293b" font-size="11">ReuseRecommendations &amp; Approvals</text>

      <!-- Badge bottom -->
      <rect x="15" y="208" width="280" height="18" rx="4" fill="#0284c7" fill-opacity="0.1" />
      <text x="155" y="220" fill="#0369a1" font-size="9.5" font-weight="600" text-anchor="middle">ORM: Django 5 Object-Relational Models</text>
    </g>

    <!-- Card 2: FAISS Vector Indices -->
    <g transform="translate(15, 320)">
      <rect x="0" y="0" width="310" height="235" rx="8" fill="#f5f3ff" stroke="#c4b5fd" stroke-width="1.5" filter="url(#cardShadow)" />
      <!-- Header -->
      <rect x="0" y="0" width="310" height="42" rx="8" fill="#ede9fe" />
      <!-- Vector Brain Icon -->
      <circle cx="30" cy="21" r="14" fill="#7c3aed" />
      <path d="M 23 21 L 37 21 M 30 14 L 30 28 M 25 16 L 35 26 M 25 26 L 35 16" stroke="#ffffff" stroke-width="2" />
      <text x="50" y="22" fill="#5b21b6" font-size="13" font-weight="700">FAISS Vector Indices</text>
      <text x="50" y="34" fill="#7c3aed" font-size="9.5" font-weight="600">Facebook AI Dense Vector Engine</text>

      <!-- Items -->
      <circle cx="20" cy="62" r="3" fill="#7c3aed" />
      <text x="30" y="66" fill="#1e293b" font-size="11" font-weight="600">faiss_vector_index.bin (Projects)</text>

      <circle cx="20" cy="88" r="3" fill="#7c3aed" />
      <text x="30" y="92" fill="#1e293b" font-size="11">faiss_code_index.bin (AST Code)</text>

      <circle cx="20" cy="114" r="3" fill="#7c3aed" />
      <text x="30" y="118" fill="#1e293b" font-size="11">512-Dimension Feature Spaces</text>

      <circle cx="20" cy="140" r="3" fill="#7c3aed" />
      <text x="30" y="144" fill="#1e293b" font-size="11">IndexFlatIP Inner Product Metric</text>

      <circle cx="20" cy="166" r="3" fill="#7c3aed" />
      <text x="30" y="170" fill="#1e293b" font-size="11">Sub-Millisecond k-NN Search Latency</text>

      <circle cx="20" cy="192" r="3" fill="#7c3aed" />
      <text x="30" y="196" fill="#1e293b" font-size="11">Persistent Binary Serialization</text>

      <!-- Badge bottom -->
      <rect x="15" y="208" width="280" height="18" rx="4" fill="#7c3aed" fill-opacity="0.1" />
      <text x="155" y="220" fill="#6d28d9" font-size="9.5" font-weight="600" text-anchor="middle">FAISS-CPU • High-Throughput Matching</text>
    </g>

    <!-- Card 3: Media & Document Filesystem -->
    <g transform="translate(15, 575)">
      <rect x="0" y="0" width="310" height="235" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" filter="url(#cardShadow)" />
      <!-- Header -->
      <rect x="0" y="0" width="310" height="42" rx="8" fill="#f1f5f9" />
      <!-- Folder / Doc Icon -->
      <circle cx="30" cy="21" r="14" fill="#0d9488" />
      <path d="M 23 16 L 27 16 L 29 18 L 37 18 L 37 26 L 23 26 Z" fill="#ffffff" />
      <text x="50" y="22" fill="#0f172a" font-size="13" font-weight="700">Document &amp; File Storage</text>
      <text x="50" y="34" fill="#0d9488" font-size="9.5" font-weight="600">Django MEDIA_ROOT / Cloud Object Store</text>

      <!-- Items -->
      <circle cx="20" cy="62" r="3" fill="#0d9488" />
      <text x="30" y="66" fill="#1e293b" font-size="11" font-weight="600">Raw Uploaded Documents</text>
      <text x="30" y="80" fill="#64748b" font-size="10">PDF, DOCX, TXT Specifications (/project_docs/)</text>

      <circle cx="20" cy="102" r="3" fill="#0d9488" />
      <text x="30" y="106" fill="#1e293b" font-size="11" font-weight="600">Uploaded Code Repositories</text>
      <text x="30" y="120" fill="#64748b" font-size="10">ZIP archives, unpacked files, source trees</text>

      <circle cx="20" cy="142" r="3" fill="#0d9488" />
      <text x="30" y="146" fill="#1e293b" font-size="11" font-weight="600">Reusable Component Bundles</text>
      <text x="30" y="160" fill="#64748b" font-size="10">Exportable ZIP packages for approved reuse</text>

      <circle cx="20" cy="182" r="3" fill="#0d9488" />
      <text x="30" y="186" fill="#1e293b" font-size="11">Generated Audit Reports</text>

      <!-- Badge bottom -->
      <rect x="15" y="208" width="280" height="18" rx="4" fill="#0d9488" fill-opacity="0.1" />
      <text x="155" y="220" fill="#0f766e" font-size="9.5" font-weight="600" text-anchor="middle">Local Storage / AWS S3 Compatible</text>
    </g>

    <!-- Storage Footnote -->
    <rect x="15" y="830" width="310" height="65" rx="6" fill="#ffffff" stroke="#e2e8f0" />
    <text x="25" y="850" fill="#0369a1" font-size="10" font-weight="700">PERSISTENCE &amp; REPRODUCIBILITY</text>
    <text x="25" y="866" fill="#64748b" font-size="9.5">• Relational Consistency via Django ORM</text>
    <text x="25" y="880" fill="#64748b" font-size="9.5">• Dual FAISS indices auto-synced on ingest</text>
  </g>

  <!-- ========================================================================= -->
  <!-- CROSS-LAYER CONNECTING ARROWS & ANNOTATIONS                               -->
  <!-- ========================================================================= -->
  <!-- Arrow 1: Frontend -> Application Server (HTTP REST / Uploads) -->
  <g>
    <!-- Upper Flow: Proposals / Requests -->
    <path d="M 315 150 L 350 150" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrowBlue)" />
    <!-- Label -->
    <rect x="290" y="128" width="85" height="18" rx="3" fill="#ffffff" stroke="#bae6fd" />
    <text x="332" y="141" fill="#0369a1" font-size="9" font-weight="700" text-anchor="middle">REST APIs</text>

    <!-- Mid Flow: Multipart File Uploads (Docs & ZIPs) -->
    <path d="M 315 220 L 350 220" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrowBlue)" />
    <rect x="270" y="198" width="125" height="18" rx="3" fill="#ffffff" stroke="#bae6fd" />
    <text x="332" y="211" fill="#0369a1" font-size="8.5" font-weight="700" text-anchor="middle">Multipart (PDF / ZIP)</text>

    <!-- Manager Approvals / Decisions -->
    <path d="M 315 450 L 350 450" stroke="#ea580c" stroke-width="2.5" marker-end="url(#arrowOrange)" />
    <rect x="275" y="428" width="115" height="18" rx="3" fill="#ffffff" stroke="#fed7aa" />
    <text x="332" y="441" fill="#c2410c" font-size="8.5" font-weight="700" text-anchor="middle">Approve / Reject</text>

    <!-- Return Scan Results / Analytics -->
    <path d="M 350 510 L 315 510" stroke="#16a34a" stroke-width="2.5" marker-end="url(#arrowGreen)" />
    <rect x="270" y="488" width="125" height="18" rx="3" fill="#ffffff" stroke="#bbf7d0" />
    <text x="332" y="501" fill="#15803d" font-size="8.5" font-weight="700" text-anchor="middle">Scan Results &amp; ROI</text>
  </g>

  <!-- Arrow 2: Application Server <-> Relational Database -->
  <g>
    <!-- Django ORM Read/Write -->
    <path d="M 1200 150 L 1225 150" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrowBlue)" />
    <path d="M 1225 170 L 1200 170" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrowBlue)" />
    <rect x="1190" y="130" width="45" height="16" rx="3" fill="#ffffff" stroke="#bae6fd" />
    <text x="1212" y="142" fill="#0369a1" font-size="8.5" font-weight="700" text-anchor="middle">ORM</text>
  </g>

  <!-- Arrow 3: Application Server <-> FAISS Vector Indices -->
  <g>
    <!-- Vector Indexing & k-NN Query -->
    <path d="M 1200 420 L 1225 420" stroke="#7c3aed" stroke-width="2.5" marker-end="url(#arrowDarkBlue)" />
    <path d="M 1225 440 L 1200 440" stroke="#7c3aed" stroke-width="2.5" marker-end="url(#arrowDarkBlue)" />
    <rect x="1178" y="398" width="70" height="18" rx="3" fill="#ffffff" stroke="#ddd6fe" />
    <text x="1213" y="411" fill="#6d28d9" font-size="8.5" font-weight="700" text-anchor="middle">k-NN Search</text>
  </g>

  <!-- Arrow 4: Application Server <-> Document Storage -->
  <g>
    <path d="M 1200 680 L 1225 680" stroke="#0d9488" stroke-width="2.5" marker-end="url(#arrowDarkBlue)" />
    <path d="M 1225 700 L 1200 700" stroke="#0d9488" stroke-width="2.5" marker-end="url(#arrowDarkBlue)" />
    <rect x="1180" y="658" width="65" height="18" rx="3" fill="#ffffff" stroke="#99f6e4" />
    <text x="1212" y="671" fill="#0f766e" font-size="8.5" font-weight="700" text-anchor="middle">I/O Files</text>
  </g>

</svg>'''

HTML_CONTENT = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DupliSense AI — System Architecture Diagram</title>
  <style>
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
      background: #0f172a;
      color: #e2e8f0;
      display: flex;
      flex-direction: column;
      height: 100vh;
      overflow: hidden;
    }}
    header {{
      background: #1e293b;
      border-bottom: 1px solid #334155;
      padding: 12px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-shrink: 0;
    }}
    .header-title {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .badge {{
      background: #0284c7;
      color: #ffffff;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.5px;
    }}
    h1 {{
      font-size: 18px;
      font-weight: 700;
      color: #f8fafc;
    }}
    .header-subtitle {{
      font-size: 12px;
      color: #94a3b8;
    }}
    .actions {{
      display: flex;
      gap: 10px;
    }}
    button {{
      background: #0284c7;
      color: white;
      border: none;
      padding: 8px 16px;
      border-radius: 6px;
      font-weight: 600;
      font-size: 13px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
    }}
    button:hover {{
      background: #0369a1;
      transform: translateY(-1px);
    }}
    button.secondary {{
      background: #334155;
      color: #f1f5f9;
    }}
    button.secondary:hover {{
      background: #475569;
    }}
    main {{
      flex: 1;
      overflow: auto;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 24px;
      background: #090d16;
    }}
    .diagram-container {{
      max-width: 100%;
      max-height: 100%;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
      border-radius: 12px;
      background: #ffffff;
      overflow: hidden;
      display: flex;
      justify-content: center;
      align-items: center;
    }}
    svg {{
      width: 100%;
      height: auto;
      max-height: calc(100vh - 110px);
      display: block;
    }}
  </style>
</head>
<body>
  <header>
    <div class="header-title">
      <span class="badge">DupliSense AI</span>
      <div>
        <h1>Complete System Architecture Diagram</h1>
        <div class="header-subtitle">Frontend (React 19) • Backend (Django 5 REST) • AI Reasoning &amp; FAISS Dual Vector Store</div>
      </div>
    </div>
    <div class="actions">
      <button class="secondary" onclick="window.open('duplisense_architecture_diagram.svg', '_blank')">
        Open Raw SVG
      </button>
      <button onclick="downloadAsPNG()">
        Download High-Res PNG (300 DPI)
      </button>
    </div>
  </header>

  <main>
    <div class="diagram-container" id="svgContainer">
      {SVG_CONTENT}
    </div>
  </main>

  <script>
    function downloadAsPNG() {{
      const svgElement = document.querySelector('svg');
      const svgString = new XMLSerializer().serializeToString(svgElement);
      const svgBlob = new Blob([svgString], {{ type: 'image/svg+xml;charset=utf-8' }});
      const URL = window.URL || window.webkitURL || window;
      const blobURL = URL.createObjectURL(svgBlob);
      
      const image = new Image();
      image.onload = () => {{
        const canvas = document.createElement('canvas');
        // High resolution 3200 x 1960 for crystal clear print / report inclusion
        canvas.width = 3200;
        canvas.height = 1960;
        const context = canvas.getContext('2d');
        context.fillStyle = '#ffffff';
        context.fillRect(0, 0, canvas.width, canvas.height);
        context.drawImage(image, 0, 0, canvas.width, canvas.height);
        
        const png = canvas.toDataURL('image/png');
        const downloadLink = document.createElement('a');
        downloadLink.download = 'duplisense_system_architecture_diagram.png';
        downloadLink.href = png;
        document.body.appendChild(downloadLink);
        downloadLink.click();
        document.body.removeChild(downloadLink);
      }};
      image.src = blobURL;
    }}
  </script>
</body>
</html>
'''

def main():
    root = r"c:\Users\bgoku\OneDrive\Desktop\final year project"
    svg_path = os.path.join(root, "duplisense_architecture_diagram.svg")
    html_path = os.path.join(root, "duplisense_architecture_diagram.html")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(SVG_CONTENT)
    print(f"Generated SVG: {svg_path}")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    print(f"Generated HTML Preview: {html_path}")

if __name__ == "__main__":
    main()
