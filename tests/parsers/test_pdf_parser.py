"""Tests para el parser de archivos PDF."""

import struct
import zlib
from pathlib import Path

import fitz
import pytest

from llmdoc.core.document import Document
from llmdoc.core.image import Image
from llmdoc.core.paragraph import Paragraph
from llmdoc.exceptions import ParsingError
from llmdoc.parsers.pdf import PDFParser


def _make_tiny_png_bytes() -> bytes:
    """Genera un PNG RGB de 1x1 pixel blanco, válido, usando solo zlib/struct."""

    def _chunk(chunk_type: bytes, data: bytes) -> bytes:
        content = chunk_type + data
        crc = zlib.crc32(content) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + content + struct.pack(">I", crc)

    signature = b"\x89PNG\r\n\x1a\n"

    width, height = 1, 1
    bit_depth, color_type = 8, 2  # color_type 2 = RGB
    ihdr_data = struct.pack(">IIBBBBB", width, height, bit_depth, color_type, 0, 0, 0)
    ihdr_chunk = _chunk(b"IHDR", ihdr_data)

    raw_pixel = b"\x00" + bytes([255, 255, 255])  # filter byte + 1 pixel RGB blanco
    compressed = zlib.compress(raw_pixel)
    idat_chunk = _chunk(b"IDAT", compressed)

    iend_chunk = _chunk(b"IEND", b"")

    return signature + ihdr_chunk + idat_chunk + iend_chunk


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


@pytest.fixture
def sample_pdf_with_image(tmp_path: Path) -> Path:
    """Genera un PDF con texto y una imagen embebida en la primera página."""
    pdf_path = tmp_path / "sample_with_image.pdf"
    doc = fitz.open()

    page = doc.new_page()
    page.insert_text((72, 72), "Pagina con una imagen.")

    png_bytes = _make_tiny_png_bytes()
    page.insert_image(fitz.Rect(72, 150, 172, 250), stream=png_bytes)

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


def test_parse_extracts_image_block(sample_pdf_with_image: Path, tmp_path: Path):
    images_dir = tmp_path / "extracted_images"
    document = PDFParser().parse(sample_pdf_with_image, images_dir=images_dir)

    blocks = document.pages[0].blocks
    image_blocks = [b for b in blocks if isinstance(b, Image)]

    assert len(image_blocks) == 1
    image_path = Path(image_blocks[0].image_path)
    assert image_path.exists()
    assert image_path.parent == images_dir


def test_parse_without_images_dir_uses_default_folder(sample_pdf: Path):
    """Si no se pasa images_dir, no debe fallar aunque el PDF no tenga imágenes."""
    document = PDFParser().parse(sample_pdf)
    assert document.total_pages == 2


def test_parse_page_with_text_and_image_together(sample_pdf_with_image: Path, tmp_path: Path):
    """Confirma que un Paragraph y un Image pueden coexistir en la misma página."""
    images_dir = tmp_path / "extracted_images"
    document = PDFParser().parse(sample_pdf_with_image, images_dir=images_dir)

    blocks = document.pages[0].blocks
    paragraph_blocks = [b for b in blocks if isinstance(b, Paragraph)]
    image_blocks = [b for b in blocks if isinstance(b, Image)]

    assert len(paragraph_blocks) == 1
    assert len(image_blocks) == 1
    assert "Pagina con una imagen" in paragraph_blocks[0].content


def test_parse_extracts_font_size(tmp_path: Path):
    """Un título con fuente más grande debe tener font_size mayor que un párrafo normal."""
    pdf_path = tmp_path / "sizes.pdf"
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Titulo Grande", fontsize=24)
    page.insert_text((72, 120), "Texto normal de cuerpo.", fontsize=10)
    doc.save(pdf_path)
    doc.close()

    document = PDFParser().parse(pdf_path)
    blocks = [b for b in document.pages[0].blocks if isinstance(b, Paragraph)]

    assert len(blocks) == 2
    titulo = next(b for b in blocks if "Titulo Grande" in b.content)
    cuerpo = next(b for b in blocks if "Texto normal" in b.content)

    assert titulo.font_size is not None
    assert cuerpo.font_size is not None
    assert titulo.font_size > cuerpo.font_size
