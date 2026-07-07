"""Bloque de imagen. Guarda referencia y descripción, no bytes crudos."""

from dataclasses import dataclass
from typing import Optional

from llmdoc.core.block import Block, BlockType


@dataclass
class Image(Block):
    image_path: Optional[str] = None
    description: Optional[str] = None

    @property
    def block_type(self) -> BlockType:
        return BlockType.IMAGE

    def __str__(self) -> str:
        return self.description or "[imagen]"
