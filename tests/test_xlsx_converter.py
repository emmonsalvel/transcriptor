from pathlib import Path

import pytest

from file_to_markdown.converters.xlsx import XlsxConverter
from file_to_markdown.errors import ConversionError

FIXTURES = Path(__file__).parent / "fixtures"


def test_convert_xlsx_emits_one_table_per_sheet() -> None:
    markdown = XlsxConverter().convert(FIXTURES / "sample.xlsx")

    assert "## Ventas" in markdown
    assert "| producto | unidades |" in markdown
    assert "| Teclado | 10 |" in markdown
    assert "## Regiones" in markdown
    assert "| region | total |" in markdown
    assert "| Andina | 100 |" in markdown


def test_empty_file_raises_conversion_error(tmp_path: Path) -> None:
    empty = tmp_path / "empty.xlsx"
    empty.write_bytes(b"")

    with pytest.raises(ConversionError):
        XlsxConverter().convert(empty)


def test_corrupt_xlsx_raises_conversion_error(tmp_path: Path) -> None:
    corrupt = tmp_path / "corrupt.xlsx"
    corrupt.write_text("no soy un xlsx", encoding="utf-8")

    with pytest.raises(ConversionError):
        XlsxConverter().convert(corrupt)
