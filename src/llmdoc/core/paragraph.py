"""Bloque de texto plano (párrafo)."""

from dataclasses import dataclass

from llmdoc.core.block import Block, BlockType


@dataclass
class Paragraph(Block):
    content: str

    @property
    def block_type(self) -> BlockType:
        return BlockType.TEXT

    def __str__(self) -> str:
        return self.content
