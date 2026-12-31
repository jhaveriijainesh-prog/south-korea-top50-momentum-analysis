from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
MARKDOWN_PATH = REPORTS / "research_paper.md"


def generate_docx(markdown_text: str) -> None:
    document = Document()
    title = "Comeback Momentum, Chart Re-Entry, and Fandom Intensity Analysis of South Korea Top 50 Playlist"
    document.add_heading(title, 0)
    subtitle = document.add_paragraph("Synthetic Data Science Research Project")
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    document.add_paragraph("Prepared for Atlantic Recording Corporation / Unified Mentor")
    document.add_page_break()

    for block in markdown_text.split("\n\n"):
        block = block.strip()
        if not block:
            continue
        if block.startswith("# "):
            document.add_heading(block[2:].strip(), 1)
        elif block.startswith("## "):
            document.add_heading(block[3:].strip(), 2)
        elif block.startswith("- "):
            for line in block.splitlines():
                if line.startswith("- "):
                    document.add_paragraph(line[2:].strip(), style="List Bullet")
        else:
            document.add_paragraph(block)

    document.save(REPORTS / "research_paper.docx")


def generate_pdf(markdown_text: str) -> None:
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Cover",
            parent=styles["Title"],
            alignment=TA_CENTER,
            spaceAfter=18,
        )
    )
    output = REPORTS / "research_paper.pdf"
    pdf = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54,
    )
    story = [
        Paragraph(
            "Comeback Momentum, Chart Re-Entry, and Fandom Intensity Analysis "
            "of South Korea Top 50 Playlist",
            styles["Cover"],
        ),
        Paragraph("Synthetic Data Science Research Project", styles["Heading2"]),
        Spacer(1, 12),
        Paragraph(
            "Prepared for Atlantic Recording Corporation / Unified Mentor",
            styles["Normal"],
        ),
        Spacer(1, 24),
        Paragraph("Initial working version: 2026-12-31", styles["Normal"]),
        PageBreak(),
    ]

    for line in markdown_text.splitlines():
        line = line.strip()
        if not line or line.startswith("---"):
            continue
        safe = line.replace("&", "&amp;")
        if line.startswith("# "):
            story.append(Paragraph(safe[2:], styles["Heading1"]))
            story.append(Spacer(1, 8))
        elif line.startswith("## "):
            story.append(Paragraph(safe[3:], styles["Heading2"]))
            story.append(Spacer(1, 6))
        elif line.startswith("- "):
            story.append(Paragraph("- " + safe[2:], styles["Normal"]))
        else:
            story.append(Paragraph(safe, styles["Normal"]))
            story.append(Spacer(1, 4))

    pdf.build(story)


def main() -> None:
    markdown_text = MARKDOWN_PATH.read_text(encoding="utf-8")
    generate_docx(markdown_text)
    generate_pdf(markdown_text)
    print("Generated reports/research_paper.docx")
    print("Generated reports/research_paper.pdf")


if __name__ == "__main__":
    main()
