"""ReportLab PDF builder turning corpus_specs into structured multi-page university PDFs."""

from pathlib import Path
from typing import Dict, Any, List
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)


def _draw_chrome(canvas, doc, header_title: str, footer_left: str):
    canvas.saveState()
    width, height = letter
    margin = 0.72 * inch

    # Running Header
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.setFillColor(colors.HexColor("#334155"))
    canvas.drawString(margin, height - 0.48 * inch, header_title)
    canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
    canvas.setLineWidth(0.6)
    canvas.line(margin, height - 0.54 * inch, width - margin, height - 0.54 * inch)

    # Running Footer
    canvas.line(margin, 0.58 * inch, width - margin, 0.58 * inch)
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#475569"))
    canvas.drawString(margin, 0.42 * inch, footer_left)
    canvas.drawRightString(width - margin, 0.42 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf_from_spec(spec: Dict[str, Any], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / spec["filename"]

    doc = BaseDocTemplate(
        str(out_path),
        pagesize=letter,
        leftMargin=0.85 * inch,
        rightMargin=0.85 * inch,
        topMargin=0.78 * inch,
        bottomMargin=0.78 * inch,
        title=spec["title"],
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    template = PageTemplate(
        id="policy",
        frames=[frame],
        onPage=lambda c, d: _draw_chrome(c, d, spec["header_title"], spec["footer_left"]),
    )
    doc.addPageTemplates([template])

    base_styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "DocTitle",
        parent=base_styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=4,
    )
    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=base_styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=10,
        leading=13.5,
        textColor=colors.HexColor("#334155"),
        spaceAfter=14,
    )
    sec_style = ParagraphStyle(
        "SecHeading",
        parent=base_styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=16,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=12,
        spaceAfter=6,
    )
    clause_style = ParagraphStyle(
        "ClauseTitle",
        parent=base_styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10.8,
        leading=14,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=9,
        spaceAfter=3,
    )
    body_style = ParagraphStyle(
        "PolicyBody",
        parent=base_styles["Normal"],
        fontName="Helvetica",
        fontSize=10.5,
        leading=15.0,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=7,
    )
    bullet_style = ParagraphStyle(
        "PolicyBullet",
        parent=body_style,
        leftIndent=14,
        bulletIndent=4,
        fontSize=9.6,
        leading=13.5,
        spaceAfter=3.5,
    )
    caption_style = ParagraphStyle(
        "TableCaption",
        parent=body_style,
        fontName="Helvetica-Bold",
        fontSize=9.8,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=8,
        spaceAfter=4,
    )

    story: List[Any] = [
        Paragraph(spec["title"], title_style),
        Paragraph(f"Document Code: {spec['doc_code']} | {spec['subtitle']}", subtitle_style),
    ]

    for idx, section in enumerate(spec["sections"]):
        if idx > 0 and section.get("page_break", True):
            story.append(PageBreak())
        story.append(Paragraph(section["heading"], sec_style))
        if section.get("intro"):
            story.append(Paragraph(section["intro"], body_style))

        for clause in section.get("clauses", []):
            story.append(Paragraph(clause["title"], clause_style))
            story.append(Paragraph(clause["body"], body_style))
            for item in clause.get("details", []):
                story.append(Paragraph(f"- {item}", bullet_style))
            if clause.get("scenario"):
                story.append(Paragraph(f"<b>Advisory Scenario:</b> {clause['scenario']}", bullet_style))

        tables_list = []
        if "table" in section:
            tables_list.append(section["table"])
        tables_list.extend(section.get("tables", []))

        for tbl in tables_list:
            data = [tbl["headers"]] + tbl["rows"]
            n_cols = len(tbl["headers"])
            col_widths = [doc.width / n_cols] * n_cols
            cell_style = ParagraphStyle("TblCell", fontName="Helvetica", fontSize=8.2, leading=10.5)
            hdr_style = ParagraphStyle("TblHdr", fontName="Helvetica-Bold", fontSize=8.3, leading=10.8, textColor=colors.white)
            formatted_rows = [[Paragraph(str(cell), hdr_style) for cell in data[0]]]
            for r in data[1:]:
                formatted_rows.append([Paragraph(str(cell), cell_style) for cell in r])

            t = Table(formatted_rows, colWidths=col_widths, repeatRows=1)
            t.setStyle(
                TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F1F5F9")]),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 5),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ])
            )
            story.append(KeepTogether([
                Paragraph(tbl["caption"], caption_style),
                t,
                Spacer(1, 8),
            ]))

    doc.build(story)
    return out_path


def build_all_corpus_pdfs(output_dir: Path | None = None) -> List[Path]:
    from pypdf import PdfReader
    from scripts.corpus_specs.reg_code import DOC_SPEC as REG_SPEC
    from scripts.corpus_specs.cs_syllabi import DOC_SPEC as SYL_SPEC
    from scripts.corpus_specs.financial_aid import DOC_SPEC as FIN_SPEC
    from scripts.corpus_specs.campus_it_irb import DOC_SPEC as RES_SPEC
    from scripts.corpus_specs.grad_studies import DOC_SPEC as GRAD_SPEC

    target_dir = output_dir or Path("data/raw")
    built: List[Path] = []
    total_pages = 0
    for spec in (REG_SPEC, SYL_SPEC, FIN_SPEC, RES_SPEC, GRAD_SPEC):
        pdf_path = build_pdf_from_spec(spec, target_dir)
        pages = len(PdfReader(str(pdf_path)).pages)
        total_pages += pages
        print(f"Generated {pdf_path.name}: {pages} pages ({pdf_path.stat().st_size} bytes)")
        built.append(pdf_path)
    print(f"Total generated PDF pages: {total_pages}")
    return built


if __name__ == "__main__":
    build_all_corpus_pdfs()
