from pathlib import Path

import fitz
import pytest

from llmdoc.core.document import Document
from llmdoc.core.paragraph import Paragraph
from llmdoc.exceptions import ParsingError
from llmdoc.parsers.pdf import PDFParser


@pytest.fixture
def sample_pdf(tmp_path: Path) -> Path:
    """Genera un PDF real de 2 páginas con texto, usando PyMuPDF."""
    pdf_path = tmp_path / "sample.pdf"
    doc = fitz.open()

    page1 = doc.new_page()
    page1.insert_text((72, 72), "Primer parrafo de la pagina 1.")
    page1.insert_text((72, 120), "Segundo parrafo de la pagina 1.")

    page2 = doc.new_page()
    page2.insert_text((72, 72), "Unico parrafo de la pagina 2.")

    doc.save(pdf_path)
    doc.close()
    return pdf_path


def test_supported_extensions():
    parser = PDFParser()
    assert parser.supports("archivo.pdf") is True
    assert parser.supports("archivo.docx") is False


def test_parse_returns_document_with_correct_page_count(sample_pdf: Path):
    document = PDFParser().parse(sample_pdf)

    assert isinstance(document, Document)
    assert document.total_pages == 2
    assert document.metadata["source_file"] == "sample.pdf"


def test_parse_extracts_paragraphs_per_page(sample_pdf: Path):
    document = PDFParser().parse(sample_pdf)

    page1_blocks = document.pages[0].blocks
    assert len(page1_blocks) == 2
    assert all(isinstance(b, Paragraph) for b in page1_blocks)
    assert "Primer parrafo" in page1_blocks[0].content
    assert "Segundo parrafo" in page1_blocks[1].content

    page2_blocks = document.pages[1].blocks
    assert len(page2_blocks) == 1
    assert "Unico parrafo" in page2_blocks[0].content


def test_parse_raises_on_missing_file():
    with pytest.raises(ParsingError):
        PDFParser().parse("no_existe.pdf")
