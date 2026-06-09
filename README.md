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

## Aplicación de escritorio (GUI)

Además de la CLI hay una interfaz gráfica (Tkinter) que reutiliza el mismo motor:

```bash
python -m file_to_markdown.gui      # o el entry point: file-to-markdown-gui
```

Para usuarios sin Python se distribuye como ejecutable de Windows. Consulta
[`MANUAL.md`](MANUAL.md) para el uso de la app y cómo regenerar el `.exe`.

### Limitaciones conocidas del empaquetado (PyInstaller)

- **Solo Windows x64.** El `.exe` se compila en y para Windows de 64 bits; no es
  multiplataforma. Para macOS/Linux hay que rebuildear en cada sistema.
- **Tamaño.** El ejecutable `--onefile` pesa ~65 MB porque embebe Python, Tkinter,
  pymupdf, pandas, numpy, etc.
- **Arranque lento la primera vez.** `--onefile` se autodescomprime en una carpeta
  temporal en cada ejecución; el primer arranque puede tardar varios segundos.
- **Antivirus / SmartScreen.** Al no estar firmado, Windows SmartScreen o algún
  antivirus puede marcarlo (falso positivo típico de binarios PyInstaller). Hay
  que permitir la ejecución manualmente.
- **Sin consola.** Al ser `--windowed`, no hay salida por consola; los errores se
  muestran en la propia ventana (o en `_selftest.txt` en el modo de verificación).
- **Hidden imports.** Si se añade un formato con una librería nueva que use imports
  dinámicos o archivos de datos, hay que declararla en `file-to-markdown-gui.spec`
  o el `.exe` compilará pero fallará en tiempo de ejecución.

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
