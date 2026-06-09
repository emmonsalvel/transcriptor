# file-to-markdown

Herramienta CLI en Python que convierte archivos (PDF, CSV, DOCX, XLSX, HTML)
a archivos Markdown limpios.

## Instalación

```bash
uv pip install -e ".[dev]"
# o, sin uv:
pip install -e ".[dev]"
```

## Uso

```bash
python -m file_to_markdown <ruta_entrada> -o <ruta_salida>
```

- `<ruta_entrada>` puede ser un archivo o un directorio (se procesa de forma recursiva).
  Si se omite, se usa `./input`.
- `-o/--output` indica el directorio de salida. Por defecto: `./output`.

Un archivo de entrada produce un único `.md` con el mismo nombre base.

### Modo interactivo

Con `-i/--interactive` se listan los archivos soportados del directorio y eliges
cuál(es) convertir:

```bash
python -m file_to_markdown -i            # usa ./input
python -m file_to_markdown -i mi_carpeta
```

En el menú puedes escribir un número (`2`), varios (`1,3`), `a` para todos,
o `q` para salir.

## Formatos soportados

| Formato | Extensiones      | Librería       |
|---------|------------------|----------------|
| PDF     | `.pdf`           | pymupdf        |
| CSV     | `.csv`           | pandas         |
| XLSX    | `.xlsx`          | pandas         |
| DOCX    | `.docx`          | python-docx    |
| HTML    | `.html`, `.htm`  | markdownify    |

## Desarrollo

```bash
ruff check . && ruff format .
mypy src/
pytest
```

Para añadir un formato nuevo: crea el converter en `converters/`, regístralo en
`registry.py` y añade un test con un fixture de ejemplo.
