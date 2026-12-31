from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]


def test_research_pdf_opens_and_contains_final_section():
    path = ROOT / "reports" / "research_paper.pdf"
    assert path.read_bytes().startswith(b"%PDF")
    reader = PdfReader(str(path))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    assert "Consolidated Results and Findings" in text
    assert "Synthetic" in text


def test_executive_pdf_opens_and_contains_disclaimer():
    path = ROOT / "reports" / "executive_summary.pdf"
    assert path.read_bytes().startswith(b"%PDF")
    reader = PdfReader(str(path))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    assert "Main Verified Results" in text
    assert "synthetic" in text.lower()
