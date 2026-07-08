"""Parser de archivos PDF, basado en PyMuPDF (fitz).

v1: extrae únicamente texto (Paragraph). Detección de headings, tablas
e imágenes se agrega en pasos siguientes.
"""

from pathlib import Path
from typing import Tuple

import fitz  # PyMuPDF

from llmdoc.core.document import Document
from llmdoc.core.page import Page
from llmdoc.core.paragraph import Paragraph
from llmdoc.exceptions import ParsingError
from llmdoc.parsers.base import BaseParser, PathLike

# Tipo de bloque que PyMuPDF asigna a texto en page.get_text("blocks")
_TEXT_BLOCK_TYPE = 0


class PDFParser(BaseParser):
    """Convierte un archivo PDF en un Document, un Paragraph por bloque de texto."""

    @property
    def supported_extensions(self) -> Tuple[str, ...]:
        return (".pdf",)

    def parse(self, file_path: PathLike) -> Document:
        path = Path(file_path)

        # --- REEMPLAZADO AQUÍ CON LAS EXCEPCIONES DE FITZ ---
        try:
            pdf = fitz.open(path)
        except fitz.FileNotFoundError as exc:
            raise ParsingError(f"No se encontró el archivo: {path}") from exc
        except fitz.FileDataError as exc:
            raise ParsingError(f"El archivo PDF está corrupto o no es válido: {path}") from exc
        except fitz.EmptyFileError as exc:
            raise ParsingError(f"El archivo PDF está vacío: {path}") from exc
        # ---------------------------------------------------

        document = Document(
            metadata={
                "source_file": path.name,
                "total_pages": pdf.page_count,
                "pdf_metadata": dict(pdf.metadata or {}),
            }
        )

        try:
            for page_index in range(pdf.page_count):
                document.add_page(self._parse_page(pdf, page_index))
        finally:
            pdf.close()

        return document

    def _parse_page(self, pdf: "fitz.Document", page_index: int) -> Page:
        page_number = page_index + 1
        fitz_page = pdf[page_index]
        page = Page(page_number=page_number)

        # blocks: (x0, y0, x1, y1, text, block_no, block_type)
        blocks = fitz_page.get_text("blocks")
        blocks.sort(
            key=lambda b: (round(b[1], 1), round(b[0], 1))
        )  # orden de lectura: arriba->abajo, izq->der

        for block in blocks:
            block_type = block[6]
            text = block[4].strip()

            if block_type != _TEXT_BLOCK_TYPE or not text:
                continue

            page.add_block(Paragraph(page_number=page_number, content=text))

        return page
