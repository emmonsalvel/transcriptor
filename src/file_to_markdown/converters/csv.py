from pathlib import Path

import pandas as pd

from file_to_markdown.base import BaseConverter
from file_to_markdown.converters._tables import dataframe_to_markdown
from file_to_markdown.errors import ConversionError


class CsvConverter(BaseConverter):
    """Convierte un CSV en una tabla Markdown usando pandas."""

    def convert(self, path: Path) -> str:
        if path.stat().st_size == 0:
            raise ConversionError(f"El archivo CSV está vacío: {path}")
        try:
            frame = pd.read_csv(path)
        except pd.errors.EmptyDataError as exc:
            raise ConversionError(f"El archivo CSV no tiene datos: {path}") from exc
        except (pd.errors.ParserError, UnicodeDecodeError, OSError) as exc:
            raise ConversionError(f"No se pudo leer el CSV {path}: {exc}") from exc

        if frame.empty and frame.columns.empty:
            raise ConversionError(f"El archivo CSV no tiene datos: {path}")

        return dataframe_to_markdown(frame)
