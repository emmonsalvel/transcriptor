# Manual de uso — File to Markdown (GUI)

Aplicación de escritorio para Windows que convierte archivos (PDF, CSV, DOCX,
XLSX, HTML) a Markdown limpio. Reutiliza el mismo motor de conversión que la CLI.

---

## 1. Para el usuario final

No necesitas tener Python instalado. Solo el ejecutable.

### Abrir la aplicación

1. Localiza el archivo **`file-to-markdown-gui.exe`** (carpeta `dist/` o donde te
   lo hayan entregado).
2. Haz **doble clic**. Se abre la ventana *File to Markdown*.
   - La primera vez puede tardar unos segundos en arrancar (ver *Limitaciones*).
   - Si Windows SmartScreen muestra un aviso (“Windows protegió tu PC”), pulsa
     **Más información → Ejecutar de todas formas**. Es normal en ejecutables sin
     firma digital.

### Convertir archivos

1. **Elegir la entrada** (una de las dos opciones):
   - **Seleccionar archivos…** — elige uno o varios archivos sueltos. El diálogo
     ya filtra por los formatos soportados (`.pdf`, `.csv`, `.docx`, `.xlsx`,
     `.html`, `.htm`).
   - **Seleccionar carpeta…** — elige una carpeta entera; se convierten todos los
     archivos soportados que contenga, de forma recursiva.
2. **Carpeta de destino…** — elige dónde se guardarán los `.md` generados.
3. Pulsa **Convertir**.
4. En el área **Registro** verás una línea por archivo:
   - `OK    <archivo>  ->  <salida>.md` si se convirtió.
   - `FALLO <archivo>: <motivo>` si ese archivo falló (p. ej. está corrupto o
     vacío). Los demás archivos se siguen procesando.
5. Al terminar, abajo aparece el resumen: **`N convertidos / M errores`**.

Cada archivo de entrada produce un único `.md` con el mismo nombre base. La
ventana no se congela durante la conversión (corre en segundo plano), así que
puedes convertir carpetas grandes sin que la app se bloquee.

> Nota: si dos archivos de entrada tienen el mismo nombre base (p. ej. `a.csv` y
> `a.pdf`), ambos generan `a.md` en la carpeta de destino y el segundo
> sobrescribe al primero. Usa carpetas de destino distintas si lo necesitas.

---

## 2. Para el desarrollador

### Requisitos

- Python 3.10+ y el entorno del proyecto con las dependencias de desarrollo:

```bash
uv pip install -e ".[dev]"
# o, sin uv:
pip install -e ".[dev]"
```

Esto instala también **PyInstaller** (declarado en `pyproject.toml`).

### Regenerar el ejecutable

El build está descrito en `file-to-markdown-gui.spec` (versionado en el repo), que
recolecta los *hidden imports* y datos de pymupdf, pandas, openpyxl, python-docx y
markdownify. El punto de entrada es `run_gui.py`.

Comando de build (desde la raíz del proyecto, en Windows):

```powershell
.venv\Scripts\pyinstaller.exe --noconfirm --clean file-to-markdown-gui.spec
```

El resultado queda en **`dist\file-to-markdown-gui.exe`** (un único archivo,
modo `--windowed`, sin consola).

### Verificar el ejecutable sin abrir la GUI

El lanzador admite un modo oculto `--selftest <entrada> <salida>` que convierte
usando el binario empaquetado y escribe un informe en `<salida>\_selftest.txt`:

```powershell
dist\file-to-markdown-gui.exe --selftest tests\fixtures\sample.csv test_exe_out
```

(El doble clic, sin argumentos, sigue abriendo la interfaz gráfica normal.)

### Detalles del `.spec`

- `--onefile` + `--windowed` (sin consola negra).
- `collect_submodules` para `fitz`/`pymupdf`, `pandas`, `openpyxl`, `docx`,
  `markdownify`, `bs4`.
- `collect_data_files` para `docx` y `openpyxl`.
- `collect_dynamic_libs` para las librerías nativas de pymupdf.

Si añades un formato nuevo con una librería que use imports dinámicos o archivos
de datos, agrégala a las listas correspondientes del `.spec` y vuelve a buildear.
