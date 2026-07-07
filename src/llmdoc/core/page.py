from dataclasses import dataclass, field
from typing import List

from llmdoc.core.block import Block, BlockType


@dataclass
class Page:
    """Representa una página del documento, compuesta por una lista de bloques."""

    page_number: int
    blocks: List[Block] = field(default_factory=list)

    def add_block(self, block: Block) -> None:
        """Añade un bloque a la página."""
        self.blocks.append(block)

    def blocks_by_type(self, block_type: BlockType) -> List[Block]:
        """Devuelve los bloques de un tipo específico (útil para analyzers/optimizers)."""
        return [b for b in self.blocks if b.block_type == block_type]

    @property
    def is_empty(self) -> bool:
        return len(self.blocks) == 0

    def __str__(self) -> str:
        return "\n".join(str(b) for b in self.blocks)
