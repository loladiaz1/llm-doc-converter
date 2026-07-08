"""Interfaz común para los analizadores estructurales."""

from abc import ABC, abstractmethod

from llmdoc.core.document import Document


class BaseAnalyzer(ABC):
    """Contrato para cualquier analizador que reclasifique o enriquezca bloques
    del modelo interno (Document), sin volver a tocar el archivo de origen."""

    @abstractmethod
    def analyze(self, document: Document) -> Document:
        """Recibe un Document ya parseado y devuelve un Document con los
        bloques reclasificados/enriquecidos según la lógica del analizador."""
        ...
