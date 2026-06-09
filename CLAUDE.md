Proyecto: file-to-markdown
Herramienta CLI en Python que convierte archivos (PDF, CSV, DOCX, XLSX, HTML)
a archivos Markdown limpios.
Comandos

Instalar dependencias: uv pip install -e ".[dev]"
Ejecutar la CLI: python -m file_to_markdown <ruta_entrada> -o <ruta_salida>
Tests: pytest
Lint y formato: ruff check . && ruff format .
Type check: mypy src/

Ejecuta ruff check ., ruff format . y pytest antes de cada commit.
Estructura del proyecto

src/file_to_markdown/ — código fuente

__main__.py — entrada de `python -m file_to_markdown`; delega en cli.main()
cli.py — parseo de argumentos (argparse) y función main()
gui.py — app de escritorio (Tkinter); reutiliza core, no convierte por su cuenta
core.py — orquesta lectura, conversión y escritura
registry.py — mapea extensión de archivo → converter
base.py — define la interfaz BaseConverter
errors.py — define la excepción ConversionError
converters/ — un módulo por formato (pdf.py, csv.py, docx.py, xlsx.py, html.py)
  _tables.py — helper compartido para renderizar DataFrames como tablas markdown


tests/ — espejo de la estructura de src/, con fixtures en tests/fixtures/
output/ — markdown generado (está en .gitignore)

Convenciones de código

Indentación de 4 espacios. Type hints obligatorios en funciones públicas.
Cada converter implementa la interfaz BaseConverter con un método
convert(self, path: Path) -> str que devuelve markdown.
Para añadir soporte de un formato nuevo: crea el converter en converters/,
regístralo en registry.py y añade un test con un fixture de ejemplo.
Maneja archivos corruptos o vacíos con una excepción ConversionError,
nunca con un crash silencioso.

Librerías a usar (no improvisar otras sin avisar)

PDF: pymupdf (fitz)
DOCX: python-docx
CSV/XLSX: pandas (las tablas se convierten a tablas markdown)
HTML: markdownify

Reglas de la salida Markdown

Codificación UTF-8 siempre.
Conserva la jerarquía de encabezados del original cuando exista.
Las tablas se emiten como tablas markdown estándar (con pipes).
Un archivo de entrada produce un único .md con el mismo nombre base.

No hacer

No añadas comentarios excesivos en el código.
No proceses archivos fuera del directorio indicado por el usuario.
No instales dependencias nuevas sin proponerlo primero.