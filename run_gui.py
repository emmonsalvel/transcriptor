"""Entry point para el build de PyInstaller: lanza la GUI de file-to-markdown.

Por defecto (doble clic, sin argumentos) abre la interfaz gráfica. Acepta un
modo oculto `--selftest <entrada> <salida>` que convierte sin abrir la ventana;
se usa solo para validar el ejecutable empaquetado y escribe un informe en
<salida>/_selftest.txt (la app es --windowed y no tiene consola).
"""

import sys


def _selftest(input_path: str, output_dir: str) -> int:
    from pathlib import Path

    from file_to_markdown.core import convert_path

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    results = convert_path(Path(input_path), out)
    lines = [
        f"{'OK' if r.ok else 'FALLO'}\t{r.source.name}\t{r.output or r.error}" for r in results
    ]
    (out / "_selftest.txt").write_text("\n".join(lines), encoding="utf-8")
    return 0 if results and all(r.ok for r in results) else 2


def main() -> int:
    if len(sys.argv) >= 4 and sys.argv[1] == "--selftest":
        return _selftest(sys.argv[2], sys.argv[3])
    from file_to_markdown.gui import main as gui_main

    return gui_main()


if __name__ == "__main__":
    raise SystemExit(main())
