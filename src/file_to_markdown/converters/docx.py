from pathlib import Path

import docx
from docx.opc.exceptions import PackageNotFoundError

from file_to_markdown.base import BaseConverter
from file_to_markdown.errors import ConversionError


class DocxConverter(BaseConverter):
    """Convierte un DOCX a Markdown conservando la jerarquía de encabezados."""

    def convert(self, path: Path) -> str:
        if path.stat().st_size == 0:
            raise ConversionError(f"El archivo DOCX está vacío: {path}")
        try:
            document = docx.Document(str(path))
        except PackageNotFoundError as exc:
            raise ConversionError(f"El archivo DOCX está corrupto o no es válido: {path}") from exc
        except Exception as exc:
            raise ConversionError(f"No se pudo leer el DOCX {path}: {exc}") from exc

        parts: list[str] = []
        for paragraph in document.paragraphs:
            text = paragraph.text.strip()
            if not text:
                continue
            level = _heading_level(paragraph.style.name if paragraph.style else "")
            if level:
                parts.append("#" * level + " " + text)
            else:
                parts.append(text)

        if not parts:
            raise ConversionError(f"El DOCX no contiene texto: {path}")

        return "\n\n".join(parts) + "\n"


def _heading_level(style_name: str) -> int:
    """Devuelve el nivel de encabezado (1-6) o 0 si el párrafo no es un heading."""
    prefix = "Heading "
    if style_name.startswith(prefix):
        try:
            return min(int(style_name[len(prefix) :]), 6)
        except ValueError:
            return 0
    if style_name == "Title":
        return 1
    return 0
