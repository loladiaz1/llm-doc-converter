"""Bloque de título/encabezado, con nivel jerárquico (H1, H2, ...)."""

from dataclasses import dataclass

from llmdoc.core.block import Block, BlockType


@dataclass
class Heading(Block):
    content: str
    level: int = 1

    @property
    def block_type(self) -> BlockType:
        return BlockType.HEADING

    def __str__(self) -> str:
        return self.content
