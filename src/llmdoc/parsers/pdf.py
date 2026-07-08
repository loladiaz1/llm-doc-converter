"""Parser de archivos PDF, basado en PyMuPDF (fitz).

v3: extrae texto (Paragraph, con font_size) e imágenes (Image).
Detección de headings y tablas se agrega en pasos siguientes.
"""

from pathlib import Path
from typing import Tuple

import fitz  # PyMuPDF

from llmdoc.core.document import Document
from llmdoc.core.image import Image
from llmdoc.core.page import Page
from llmdoc.core.paragraph import Paragraph
from llmdoc.exceptions import ParsingError
from llmdoc.parsers.base import BaseParser, PathLike

# Tipo de bloque que PyMuPDF asigna a texto en page.get_text("dict")
_TEXT_BLOCK_TYPE = 0


class PDFParser(BaseParser):
    """Convierte un archivo PDF en un Document, mapeando bloques de texto e imágenes."""

    @property
    def supported_extensions(self) -> Tuple[str, ...]:
        return (".pdf",)

    def parse(self, file_path: PathLike, images_dir: PathLike | None = None) -> Document:
        path = Path(file_path)

        try:
            pdf = fitz.open(path)
        except fitz.FileNotFoundError as exc:
            raise ParsingError(f"No se encontró el archivo: {path}") from exc
        except fitz.FileDataError as exc:
            raise ParsingError(f"El archivo PDF está corrupto o no es válido: {path}") from exc
        except fitz.EmptyFileError as exc:
            raise ParsingError(f"El archivo PDF está vacío: {path}") from exc

        # Define el directorio de salida para las imágenes extraídas
        output_dir = Path(images_dir) if images_dir else path.parent / f"{path.stem}_images"

        document = Document(
            metadata={
                "source_file": path.name,
                "total_pages": pdf.page_count,
                "pdf_metadata": dict(pdf.metadata or {}),
            }
        )

        try:
            for page_index in range(pdf.page_count):
                document.add_page(self._parse_page(pdf, page_index, output_dir))
        finally:
            pdf.close()

        return document

    def _parse_page(self, pdf: "fitz.Document", page_index: int, output_dir: Path) -> Page:
        page_number = page_index + 1
        fitz_page = pdf[page_index]
        page = Page(page_number=page_number)

        # 1. Extraer bloques de texto, incluyendo tamaño de fuente por bloque
        text_dict = fitz_page.get_text("dict")
        raw_blocks = text_dict.get("blocks", [])
        raw_blocks.sort(key=lambda b: (round(b["bbox"][1], 1), round(b["bbox"][0], 1)))

        for raw_block in raw_blocks:
            if raw_block.get("type") != _TEXT_BLOCK_TYPE:
                continue

            paragraph = self._build_paragraph(raw_block, page_number)
            if paragraph is not None:
                page.add_block(paragraph)

        # 2. Extraer e incorporar imágenes independientes de la página
        for image_block in self._extract_images(pdf, fitz_page, page_number, output_dir):
            page.add_block(image_block)

        return page

    def _build_paragraph(self, raw_block: dict, page_number: int) -> Paragraph | None:
        """Combina las líneas/spans de un bloque de texto en un único Paragraph,
        calculando el tamaño de fuente dominante del bloque."""
        line_texts = []
        font_sizes = []

        for line in raw_block.get("lines", []):
            span_texts = []
            for span in line.get("spans", []):
                span_text = span.get("text", "")
                if span_text:
                    span_texts.append(span_text)
                    font_sizes.append(span.get("size", 0.0))
            if span_texts:
                line_texts.append("".join(span_texts))

        content = "\n".join(line_texts).strip()
        if not content:
            return None

        # Tamaño dominante: el máximo de los spans (un título suele tener
        # al menos un span con fuente más grande que el resto del párrafo).
        font_size = max(font_sizes) if font_sizes else None

        return Paragraph(page_number=page_number, content=content, font_size=font_size)

    def _extract_images(
        self,
        pdf: "fitz.Document",
        fitz_page: "fitz.Page",
        page_number: int,
        output_dir: Path,
    ) -> list[Image]:
        images: list[Image] = []

        # get_images devuelve una lista de tuplas de información de la imagen del PDF
        for image_index, image_info in enumerate(fitz_page.get_images(full=True), start=1):
            xref = image_info[0]
            base_image = pdf.extract_image(xref)
            extension = base_image["ext"]
            image_bytes = base_image["image"]

            # Nos aseguramos de crear el directorio de destino si no existe todavía
            output_dir.mkdir(parents=True, exist_ok=True)

            image_filename = f"page{page_number}_img{image_index}.{extension}"
            image_path = output_dir / image_filename

            # Guardar la imagen extraída en el sistema de archivos
            image_path.write_bytes(image_bytes)

            images.append(
                Image(
                    page_number=page_number,
                    image_path=str(image_path),
                    description=None,  # Para implementar con algún modelo VLM más adelante si es necesario
                )
            )

        return images
