"""Bloque de texto plano (párrafo)."""

from dataclasses import dataclass
from typing import Optional

from llmdoc.core.block import Block, BlockType


@dataclass
class Paragraph(Block):
    content: str
    font_size: Optional[float] = None
    """Tamaño de fuente dominante del bloque, si el formato de origen lo provee
    (ej. PDF). None para formatos que no tengan este concepto. Lo usa
    analyzers/headings.py para inferir si este párrafo es en realidad un título."""

    @property
    def block_type(self) -> BlockType:
        return BlockType.TEXT

    def __str__(self) -> str:
        return self.content
