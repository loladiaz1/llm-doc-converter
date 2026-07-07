from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, List

from llmdoc.core.block import Block
from llmdoc.core.page import Page


@dataclass
class Document:
    """Representa el documento completo: colección de páginas + metadata."""

    pages: List[Page] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def add_page(self, page: Page) -> None:
        self.pages.append(page)

    @property
    def total_pages(self) -> int:
        return len(self.pages)

    def all_blocks(self) -> Iterator[Block]:
        """Itera sobre todos los bloques del documento, sin importar la página."""
        for page in self.pages:
            yield from page.blocks

    def __str__(self) -> str:
        return "\n\n".join(str(p) for p in self.pages)
