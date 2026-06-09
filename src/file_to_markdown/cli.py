import argparse
from pathlib import Path

from file_to_markdown.core import (
    ConversionResult,
    convert_file,
    convert_path,
    list_supported_files,
)
from file_to_markdown.registry import supported_extensions


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="file-to-markdown",
        description="Convierte archivos (PDF, CSV, DOCX, XLSX, HTML) a Markdown.",
    )
    parser.add_argument(
        "input",
        type=Path,
        nargs="?",
        default=Path("input"),
        help="Archivo o directorio a convertir (por defecto: ./input).",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("output"),
        help="Directorio de salida (por defecto: ./output).",
    )
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Lista los archivos del directorio y permite elegir cuál(es) convertir.",
    )
    return parser


def _parse_selection(raw: str, count: int) -> list[int] | None:
    """Interpreta lo que escribe el usuario en el menú.

    Acepta números separados por comas o espacios (p. ej. "1,3" o "2 4"),
    o "a"/"all"/"todos" para todos. Devuelve los índices (base 0) elegidos,
    o None si la entrada no es válida.
    """
    text = raw.strip().lower()
    if text in {"a", "all", "todos"}:
        return list(range(count))

    indices: list[int] = []
    for token in text.replace(",", " ").split():
        if not token.isdigit():
            return None
        number = int(token)
        if not 1 <= number <= count:
            return None
        if number - 1 not in indices:
            indices.append(number - 1)
    return indices or None


def _select_interactively(files: list[Path], base: Path) -> list[Path] | None:
    """Muestra el menú y devuelve los archivos elegidos, o None si el usuario cancela."""
    print(f"Archivos soportados en '{base}':\n")
    for position, file_path in enumerate(files, start=1):
        print(f"  {position}. {file_path.relative_to(base)}")
    print("\nElige por número (ej. 1,3), 'a' para todos, o 'q' para salir.")

    while True:
        try:
            raw = input("> ")
        except EOFError:
            return None
        if raw.strip().lower() in {"q", "quit", "salir"}:
            return None
        selection = _parse_selection(raw, len(files))
        if selection is None:
            print("Entrada no válida. Intenta de nuevo.")
            continue
        return [files[i] for i in selection]


def _run_interactive(input_path: Path, output_dir: Path) -> int:
    if not input_path.is_dir():
        print(f"El modo interactivo requiere un directorio. '{input_path}' no lo es.")
        return 1

    files = list_supported_files(input_path)
    if not files:
        print(
            f"No hay archivos soportados en '{input_path}'. "
            f"Extensiones soportadas: {', '.join(supported_extensions())}"
        )
        return 1

    chosen = _select_interactively(files, input_path)
    if not chosen:
        print("Operación cancelada.")
        return 1

    results = [convert_file(file_path, output_dir) for file_path in chosen]
    return _report(results, output_dir)


def _report(results: list[ConversionResult], output_dir: Path) -> int:
    ok = [r for r in results if r.ok]
    failed = [r for r in results if not r.ok]

    for result in ok:
        print(f"OK   {result.source} -> {result.output}")
    for result in failed:
        print(f"FALLO {result.source}: {result.error}")

    print(f"\nConvertidos {len(ok)}/{len(results)} archivos en '{output_dir}'.")
    return 0 if not failed else 1


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.interactive:
        if not args.input.exists():
            parser.error(f"La ruta de entrada no existe: {args.input}")
        return _run_interactive(args.input, args.output)

    try:
        results = convert_path(args.input, args.output)
    except FileNotFoundError as exc:
        parser.error(str(exc))

    if not results:
        print(
            "No se encontraron archivos soportados. "
            f"Extensiones soportadas: {', '.join(supported_extensions())}"
        )
        return 1

    return _report(results, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
