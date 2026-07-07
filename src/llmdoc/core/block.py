"""Clase base abstracta para cualquier bloque de contenido del documento."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum


class BlockType(Enum):
    TEXT = "text"
    HEADING = "heading"
    TABLE = "table"
    IMAGE = "image"


@dataclass
class Block(ABC):
    """Contrato común para todos los tipos de bloque.

    No se instancia directamente: usar Paragraph, Heading, Table o Image.
    """

    page_number: int

    @property
    @abstractmethod
    def block_type(self) -> BlockType:
        """Identifica el tipo concreto de bloque (útil para analyzers/optimizers/exporters)."""
        ...

    def __str__(self) -> str:
        raise NotImplementedError
