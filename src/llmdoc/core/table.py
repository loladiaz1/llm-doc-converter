"""Bloque de tabla estructurada (headers + filas)."""

from dataclasses import dataclass, field
from typing import List

from llmdoc.core.block import Block, BlockType


@dataclass
class Table(Block):
    headers: List[str] = field(default_factory=list)
    rows: List[List[str]] = field(default_factory=list)

    @property
    def block_type(self) -> BlockType:
        return BlockType.TABLE

    def __str__(self) -> str:
        # Representación mínima; el formato final (compacto, JSON, etc.)
        # lo decide el exporter/optimizer correspondiente, no el modelo.
        return f"Table({len(self.rows)} filas x {len(self.headers)} columnas)"
