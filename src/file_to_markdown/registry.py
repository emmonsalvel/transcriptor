from file_to_markdown.base import BaseConverter
from file_to_markdown.converters import (
    CsvConverter,
    DocxConverter,
    HtmlConverter,
    PdfConverter,
    XlsxConverter,
)

_REGISTRY: dict[str, BaseConverter] = {
    ".pdf": PdfConverter(),
    ".csv": CsvConverter(),
    ".xlsx": XlsxConverter(),
    ".docx": DocxConverter(),
    ".html": HtmlConverter(),
    ".htm": HtmlConverter(),
}


def get_converter(extension: str) -> BaseConverter | None:
    """Devuelve el converter para una extensión (p. ej. ".csv"), o None si no hay soporte."""
    return _REGISTRY.get(extension.lower())


def supported_extensions() -> list[str]:
    """Lista las extensiones soportadas, ordenadas."""
    return sorted(_REGISTRY)
