from pathlib import Path

import pandas as pd

from file_to_markdown.base import BaseConverter
from file_to_markdown.converters._tables import dataframe_to_markdown
from file_to_markdown.errors import ConversionError


class XlsxConverter(BaseConverter):
    """Convierte un XLSX a Markdown: una tabla por hoja, con su nombre como encabezado."""

    def convert(self, path: Path) -> str:
        if path.stat().st_size == 0:
            raise ConversionError(f"El archivo XLSX está vacío: {path}")
        try:
            sheets = pd.read_excel(path, sheet_name=None)
        except ValueError as exc:
            raise ConversionError(f"No se pudo leer el XLSX {path}: {exc}") from exc
        except Exception as exc:  # openpyxl lanza errores variados ante archivos corruptos
            raise ConversionError(f"El archivo XLSX está corrupto: {path}: {exc}") from exc

        if not sheets:
            raise ConversionError(f"El archivo XLSX no tiene hojas: {path}")

        parts: list[str] = []
        for name, frame in sheets.items():
            if frame.empty and frame.columns.empty:
                continue
            parts.append(f"## {name}\n")
            parts.append(dataframe_to_markdown(frame))

        if not parts:
            raise ConversionError(f"El archivo XLSX no tiene datos: {path}")

        return "\n".join(parts)
