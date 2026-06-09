from pathlib import Path

import fitz  # pymupdf

from file_to_markdown.base import BaseConverter
from file_to_markdown.errors import ConversionError


class PdfConverter(BaseConverter):
    """Extrae el texto de un PDF, una sección por página, usando pymupdf."""

    def convert(self, path: Path) -> str:
        if path.stat().st_size == 0:
            raise ConversionError(f"El archivo PDF está vacío: {path}")
        try:
            document = fitz.open(path)
        except Exception as exc:  # pymupdf lanza fitz.FileDataError y otros
            raise ConversionError(f"El archivo PDF está corrupto: {path}: {exc}") from exc

        try:
            if document.page_count == 0:
                raise ConversionError(f"El archivo PDF no tiene páginas: {path}")

            parts: list[str] = []
            for index, page in enumerate(document, start=1):
                text = page.get_text("text").strip()
                if not text:
                    continue
                parts.append(f"## Página {index}\n\n{text}")
        finally:
            document.close()

        if not parts:
            raise ConversionError(f"El PDF no contiene texto extraíble: {path}")

        return "\n\n".join(parts) + "\n"
