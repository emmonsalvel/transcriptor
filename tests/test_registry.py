from pathlib import Path

import pytest

from file_to_markdown.converters.csv import CsvConverter
from file_to_markdown.converters.html import HtmlConverter
from file_to_markdown.core import convert_file, convert_path
from file_to_markdown.registry import get_converter, supported_extensions

FIXTURES = Path(__file__).parent / "fixtures"


def test_registry_maps_known_extensions() -> None:
    assert isinstance(get_converter(".csv"), CsvConverter)
    assert isinstance(get_converter(".html"), HtmlConverter)
    assert isinstance(get_converter(".htm"), HtmlConverter)


def test_registry_is_case_insensitive() -> None:
    assert isinstance(get_converter(".CSV"), CsvConverter)


def test_registry_returns_none_for_unknown_extension() -> None:
    assert get_converter(".xyz") is None


def test_supported_extensions_lists_all_formats() -> None:
    exts = supported_extensions()
    assert {".pdf", ".csv", ".xlsx", ".docx", ".html", ".htm"} <= set(exts)


def test_convert_file_writes_markdown(tmp_path: Path) -> None:
    out = tmp_path / "output"
    result = convert_file(FIXTURES / "sample.csv", out)

    assert result.ok
    assert result.output == out / "sample.md"
    assert result.output.exists()
    assert "| nombre | edad | ciudad |" in result.output.read_text(encoding="utf-8")


def test_convert_file_unsupported_extension_fails_gracefully(tmp_path: Path) -> None:
    unsupported = tmp_path / "note.xyz"
    unsupported.write_text("hola", encoding="utf-8")

    result = convert_file(unsupported, tmp_path / "output")

    assert not result.ok
    assert "no soportada" in (result.error or "").lower()


def test_convert_path_directory_skips_failures(tmp_path: Path) -> None:
    src = tmp_path / "src"
    src.mkdir()
    (src / "good.csv").write_text("a,b\n1,2\n", encoding="utf-8")
    (src / "broken.csv").write_text("", encoding="utf-8")  # vacío -> ConversionError
    (src / "ignored.xyz").write_text("nada", encoding="utf-8")  # extensión no soportada

    results = convert_path(src, tmp_path / "output")

    # El .xyz se ignora; quedan los dos .csv (uno OK, uno fallido).
    assert len(results) == 2
    assert sum(r.ok for r in results) == 1
    assert sum(not r.ok for r in results) == 1


def test_convert_path_missing_input_raises() -> None:
    with pytest.raises(FileNotFoundError):
        convert_path(Path("no_existe_12345"), Path("output"))
