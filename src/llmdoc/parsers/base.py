"""Interfaz que debe implementar cualquier parser de formato de entrada."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Tuple, Union

from llmdoc.core.document import Document

PathLike = Union[str, Path]


class BaseParser(ABC):
    """Contrato común para todos los parsers (PDF, y en el futuro DOCX, HTML, etc.)."""

    @property
    @abstractmethod
    def supported_extensions(self) -> Tuple[str, ...]:
        """Extensiones de archivo que este parser sabe procesar, ej: (".pdf",)."""
        ...

    @abstractmethod
    def parse(self, file_path: PathLike) -> Document:
        """Convierte el archivo en el modelo interno Document."""
        ...

    def supports(self, file_path: PathLike) -> bool:
        """Indica si este parser puede procesar el archivo dado, según su extensión."""
        return Path(file_path).suffix.lower() in self.supported_extensions
