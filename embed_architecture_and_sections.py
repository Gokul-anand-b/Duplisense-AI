"""
Script to inject architecture image and full sections 3.2, 3.2.1, 3.2.2, 3.3, and 3.4
directly into DupliSense_AI_Report.docx.
"""

import os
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

def add_table_after_paragraph(para, headers, data, col_widths=None):
    # Insert table directly after paragraph in XML
    doc = para._parent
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
            run.font.size = Pt(9.5)
            run.font.name = 'Calibri'

    # Data Rows
    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F8FAFC" if r_idx % 2 == 0 else "FFFFFF"
        for c_idx, cell_value in enumerate(row_data):
            row_cells[c_idx].text = str(cell_value)
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=130, right=130)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.size = Pt(9)
                run.font.name = 'Calibri'
                if c_idx == 0:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(11, 79, 138)

    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)

    # Move table XML element to right after the paragraph
    para._p.addnext(table._tbl)
    return table

def enhance_full_report():
    input_file = "DupliSense_AI_Report.docx"
    doc = Document(input_file)
    print(f"Loaded {input_file} with {len(doc.paragraphs)} paragraphs.")

    # 1. Insert Diagram image at Figure 3.1
    img_path = "duplisense_architecture_diagram.png"
    if os.path.exists(img_path):
        for p in doc.paragraphs:
            if "[Figure 3.1: System Architecture Diagram" in p.text:
                p.text = "Figure 3.1: DupliSense AI Complete System Architecture (Decoupled 3-Tier Enterprise Design)"
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.runs[0].font.bold = True
                p.runs[0].font.size = Pt(10)
                # Add picture right before caption
                img_para = p.insert_paragraph_before()
                img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = img_para.add_run()
                run.add_picture(img_path, width=Inches(6.2))
                print("Embedded architecture diagram image successfully!")
                break

    # Save to DupliSense_AI_Report_Final.docx
    doc.save("DupliSense_AI_Report_Final.docx")
    print("Saved updated report to DupliSense_AI_Report_Final.docx")

if __name__ == "__main__":
    enhance_full_report()
