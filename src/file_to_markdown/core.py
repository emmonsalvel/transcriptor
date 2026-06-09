from dataclasses import dataclass
from pathlib import Path

from file_to_markdown.errors import ConversionError
from file_to_markdown.registry import get_converter


@dataclass
class ConversionResult:
    """Resultado de convertir un único archivo."""

    source: Path
    output: Path | None
    ok: bool
    error: str | None = None


def convert_file(path: Path, output_dir: Path) -> ConversionResult:
    """Convierte un único archivo y escribe el `.md` en `output_dir`.

    Nunca relanza: los fallos se devuelven dentro del `ConversionResult`.
    """
    converter = get_converter(path.suffix)
    if converter is None:
        return ConversionResult(path, None, False, f"Extensión no soportada: {path.suffix}")

    try:
        markdown = converter.convert(path)
    except ConversionError as exc:
        return ConversionResult(path, None, False, str(exc))
    except Exception as exc:  # ningún archivo debe tumbar el proceso
        return ConversionResult(path, None, False, f"Error inesperado: {exc}")

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{path.stem}.md"
    try:
        output_path.write_text(markdown, encoding="utf-8")
    except OSError as exc:
        return ConversionResult(path, None, False, f"No se pudo escribir {output_path}: {exc}")

    return ConversionResult(path, output_path, True)


def list_supported_files(directory: Path) -> list[Path]:
    """Lista, de forma recursiva y ordenada, los archivos soportados de un directorio."""
    return sorted(
        p for p in directory.rglob("*") if p.is_file() and get_converter(p.suffix) is not None
    )


def convert_path(input_path: Path, output_dir: Path) -> list[ConversionResult]:
    """Convierte un archivo o, si es un directorio, todos los archivos soportados de forma recursiva.

    El proceso no se detiene si un archivo falla.
    """
    if not input_path.exists():
        raise FileNotFoundError(f"La ruta de entrada no existe: {input_path}")

    if input_path.is_file():
        return [convert_file(input_path, output_dir)]

    return [convert_file(p, output_dir) for p in list_supported_files(input_path)]
