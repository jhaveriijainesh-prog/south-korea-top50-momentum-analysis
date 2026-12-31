from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"


def markdown_to_docx(source: Path, output: Path, title: str, subtitle: str) -> None:
    document = Document()
    heading = document.add_heading(title, 0)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = document.add_paragraph(subtitle)
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    document.add_paragraph("Atlantic Recording Corporation / Unified Mentor")
    document.add_page_break()

    for block in source.read_text(encoding="utf-8").split("\n\n"):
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
    document.save(output)


def markdown_to_pdf(
    source: Path,
    output: Path,
    title: str,
    subtitle: str,
) -> None:
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Cover",
            parent=styles["Title"],
            alignment=TA_CENTER,
            spaceAfter=18,
        )
    )
    pdf = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54,
    )
    story = [
        Paragraph(title.replace("&", "&amp;"), styles["Cover"]),
        Paragraph(subtitle, styles["Heading2"]),
        Spacer(1, 12),
        Paragraph(
            "Prepared for Atlantic Recording Corporation / Unified Mentor",
            styles["Normal"],
        ),
        Spacer(1, 24),
        Paragraph("Final working report: 2026-12-31", styles["Normal"]),
        PageBreak(),
    ]

    for line in source.read_text(encoding="utf-8").splitlines():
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
    research = REPORTS / "research_paper.md"
    executive = REPORTS / "executive_summary.md"
    research_title = (
        "Comeback Momentum, Chart Re-Entry, and Fandom Intensity Analysis "
        "of South Korea Top 50 Playlist"
    )

    markdown_to_docx(
        research,
        REPORTS / "research_paper.docx",
        research_title,
        "Synthetic Data Science Research Project",
    )
    markdown_to_pdf(
        research,
        REPORTS / "research_paper.pdf",
        research_title,
        "Synthetic Data Science Research Project",
    )
    markdown_to_docx(
        executive,
        REPORTS / "executive_summary.docx",
        "Executive Summary",
        "South Korea Top 50 Comeback Momentum Analysis",
    )
    markdown_to_pdf(
        executive,
        REPORTS / "executive_summary.pdf",
        "Executive Summary",
        "South Korea Top 50 Comeback Momentum Analysis",
    )
    print("Generated research and executive summary deliverables")


if __name__ == "__main__":
    main()
