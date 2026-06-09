from pathlib import Path

from markdownify import markdownify

from file_to_markdown.base import BaseConverter
from file_to_markdown.errors import ConversionError


class HtmlConverter(BaseConverter):
    """Convierte HTML a Markdown usando markdownify, conservando los encabezados."""

    def convert(self, path: Path) -> str:
        if path.stat().st_size == 0:
            raise ConversionError(f"El archivo HTML está vacío: {path}")
        try:
            html = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            raise ConversionError(f"No se pudo leer el HTML {path}: {exc}") from exc

        if not html.strip():
            raise ConversionError(f"El archivo HTML está vacío: {path}")

        markdown = markdownify(html, heading_style="ATX").strip()
        if not markdown:
            raise ConversionError(f"El HTML no produjo contenido Markdown: {path}")

        return markdown + "\n"
