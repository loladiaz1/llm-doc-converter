"""Excepciones propias de la librería. No usamos excepciones genéricas de Python
para que el llamador pueda distinguir errores esperables (archivo corrupto,
formato no soportado) de bugs internos."""


class LLMDocError(Exception):
    """Excepción base de la librería. Todas las demás heredan de esta."""


class ParsingError(LLMDocError):
    """Error al leer o interpretar un archivo de entrada (PDF corrupto, no existe, etc.)."""


class UnsupportedFormatError(LLMDocError):
    """El archivo tiene una extensión o formato que ningún parser registrado soporta."""
