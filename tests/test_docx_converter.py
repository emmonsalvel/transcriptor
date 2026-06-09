from pathlib import Path

import pytest

from file_to_markdown.converters.docx import DocxConverter
from file_to_markdown.errors import ConversionError

FIXTURES = Path(__file__).parent / "fixtures"


def test_convert_docx_preserves_heading_hierarchy() -> None:
    markdown = DocxConverter().convert(FIXTURES / "sample.docx")

    lines = markdown.strip().splitlines()
    assert lines[0] == "# Titulo del documento"
    assert "Parrafo introductorio del documento." in markdown
    assert "## Seccion uno" in markdown
    assert "Contenido de la seccion uno." in markdown


def test_empty_file_raises_conversion_error(tmp_path: Path) -> None:
    empty = tmp_path / "empty.docx"
    empty.write_bytes(b"")

    with pytest.raises(ConversionError):
        DocxConverter().convert(empty)


def test_corrupt_docx_raises_conversion_error(tmp_path: Path) -> None:
    corrupt = tmp_path / "corrupt.docx"
    corrupt.write_text("no soy un docx", encoding="utf-8")

    with pytest.raises(ConversionError):
        DocxConverter().convert(corrupt)
