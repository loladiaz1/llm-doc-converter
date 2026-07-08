"""Detecta títulos (Heading) entre los bloques de texto (Paragraph),
comparando el tamaño de fuente de cada bloque contra el promedio del documento."""

from statistics import mean
from typing import Optional

from llmdoc.analyzers.base import BaseAnalyzer
from llmdoc.core.block import Block
from llmdoc.core.document import Document
from llmdoc.core.heading import Heading
from llmdoc.core.paragraph import Paragraph


class HeadingAnalyzer(BaseAnalyzer):
    """Reclasifica Paragraph -> Heading cuando su font_size supera el promedio
    del documento por un factor configurable.

    v1: un solo nivel de heading (level=1). Detección de niveles jerárquicos
    (H1/H2/H3 según tamaño relativo) queda para un paso futuro.
    """

    def __init__(self, threshold_ratio: float = 1.15) -> None:
        """threshold_ratio: cuánto debe superar un bloque el promedio del
        documento para considerarse heading. 1.15 = 15% más grande que el promedio."""
        self.threshold_ratio = threshold_ratio

    def analyze(self, document: Document) -> Document:
        average_size = self._average_font_size(document)

        if average_size is None:
            # Ningún bloque tiene font_size (formato de origen no lo provee, ej. texto plano).
            return document

        threshold = average_size * self.threshold_ratio

        for page in document.pages:
            page.blocks = [self._maybe_convert(block, threshold) for block in page.blocks]

        return document

    def _average_font_size(self, document: Document) -> Optional[float]:
        sizes = [
            block.font_size
            for block in document.all_blocks()
            if isinstance(block, Paragraph) and block.font_size is not None
        ]
        return mean(sizes) if sizes else None

    def _maybe_convert(self, block: Block, threshold: float) -> Block:
        if not isinstance(block, Paragraph) or block.font_size is None:
            return block

        if block.font_size > threshold:
            return Heading(page_number=block.page_number, content=block.content, level=1)

        return block
