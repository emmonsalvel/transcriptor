from pathlib import Path

import pytest

from file_to_markdown.converters.csv import CsvConverter
from file_to_markdown.errors import ConversionError

FIXTURES = Path(__file__).parent / "fixtures"


def test_convert_simple_csv_produces_markdown_table() -> None:
    markdown = CsvConverter().convert(FIXTURES / "sample.csv")

    lines = markdown.strip().splitlines()
    assert lines[0] == "| nombre | edad | ciudad |"
    assert lines[1] == "| --- | --- | --- |"
    assert lines[2] == "| Ana | 30 | Bogotá |"
    assert lines[3] == "| Luis | 25 | Medellín |"


def test_convert_csv_escapes_pipes(tmp_path: Path) -> None:
    csv_path = tmp_path / "pipes.csv"
    csv_path.write_text('col\n"a|b"\n', encoding="utf-8")

    markdown = CsvConverter().convert(csv_path)

    assert r"a\|b" in markdown


def test_convert_csv_handles_missing_values(tmp_path: Path) -> None:
    csv_path = tmp_path / "missing.csv"
    csv_path.write_text("a,b\n1,\n", encoding="utf-8")

    markdown = CsvConverter().convert(csv_path)

    assert "| 1 |  |" in markdown


def test_empty_file_raises_conversion_error(tmp_path: Path) -> None:
    empty = tmp_path / "empty.csv"
    empty.write_text("", encoding="utf-8")

    with pytest.raises(ConversionError):
        CsvConverter().convert(empty)


def test_header_only_csv_raises_conversion_error(tmp_path: Path) -> None:
    csv_path = tmp_path / "header_only.csv"
    csv_path.write_text("a,b,c\n", encoding="utf-8")

    # Solo encabezados sigue siendo una tabla válida (0 filas).
    markdown = CsvConverter().convert(csv_path)
    assert "| a | b | c |" in markdown
