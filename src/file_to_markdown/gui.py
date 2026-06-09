import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext

from file_to_markdown.core import ConversionResult, convert_path
from file_to_markdown.errors import ConversionError
from file_to_markdown.registry import supported_extensions


def _filetypes() -> list[tuple[str, str]]:
    """Construye el filtro del diálogo a partir de las extensiones soportadas."""
    patterns = " ".join(f"*{ext}" for ext in supported_extensions())
    return [("Archivos soportados", patterns), ("Todos los archivos", "*.*")]


class App:
    """Ventana principal de la GUI. Reutiliza el core; no convierte nada por su cuenta."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.inputs: list[Path] = []
        self.output_dir: Path | None = None

        root.title("File to Markdown")
        root.geometry("640x460")
        root.minsize(560, 400)

        self._build_widgets()

    def _build_widgets(self) -> None:
        entrada = tk.LabelFrame(self.root, text="Entrada")
        entrada.pack(fill="x", padx=8, pady=4)
        self.input_var = tk.StringVar(value="Nada seleccionado")
        tk.Label(entrada, textvariable=self.input_var, anchor="w").pack(fill="x", padx=8, pady=4)
        botones_in = tk.Frame(entrada)
        botones_in.pack(fill="x", padx=8, pady=4)
        tk.Button(botones_in, text="Seleccionar archivos…", command=self._pick_files).pack(
            side="left"
        )
        tk.Button(botones_in, text="Seleccionar carpeta…", command=self._pick_folder).pack(
            side="left", padx=6
        )

        destino = tk.LabelFrame(self.root, text="Destino")
        destino.pack(fill="x", padx=8, pady=4)
        self.output_var = tk.StringVar(value="Nada seleccionado")
        tk.Label(destino, textvariable=self.output_var, anchor="w").pack(fill="x", padx=8, pady=4)
        tk.Button(destino, text="Carpeta de destino…", command=self._pick_output).pack(
            padx=8, pady=4, anchor="w"
        )

        self.convert_btn = tk.Button(
            self.root, text="Convertir", command=self._start_conversion, height=2
        )
        self.convert_btn.pack(fill="x", padx=8, pady=4)

        log_frame = tk.LabelFrame(self.root, text="Registro")
        log_frame.pack(fill="both", expand=True, padx=8, pady=4)
        self.log = scrolledtext.ScrolledText(log_frame, state="disabled", height=10)
        self.log.pack(fill="both", expand=True, padx=8, pady=4)

        self.summary_var = tk.StringVar(value="")
        tk.Label(self.root, textvariable=self.summary_var, anchor="w").pack(
            fill="x", padx=8, pady=4
        )

    # --- selección -----------------------------------------------------------

    def _pick_files(self) -> None:
        paths = filedialog.askopenfilenames(
            title="Selecciona uno o varios archivos", filetypes=_filetypes()
        )
        if paths:
            self.inputs = [Path(p) for p in paths]
            if len(self.inputs) == 1:
                self.input_var.set(str(self.inputs[0]))
            else:
                self.input_var.set(f"{len(self.inputs)} archivos seleccionados")

    def _pick_folder(self) -> None:
        path = filedialog.askdirectory(title="Selecciona una carpeta de entrada")
        if path:
            self.inputs = [Path(path)]
            self.input_var.set(f"Carpeta: {path}")

    def _pick_output(self) -> None:
        path = filedialog.askdirectory(title="Selecciona la carpeta de destino")
        if path:
            self.output_dir = Path(path)
            self.output_var.set(str(self.output_dir))

    # --- log seguro ----------------------------------------------------------

    def _append_log(self, line: str) -> None:
        self.log.configure(state="normal")
        self.log.insert("end", line + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def _clear_log(self) -> None:
        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.configure(state="disabled")

    # --- conversión ----------------------------------------------------------

    def _start_conversion(self) -> None:
        if not self.inputs:
            messagebox.showwarning("Falta entrada", "Selecciona archivos o una carpeta de entrada.")
            return
        if self.output_dir is None:
            messagebox.showwarning("Falta destino", "Selecciona la carpeta de destino.")
            return

        self.convert_btn.configure(state="disabled")
        self.summary_var.set("Convirtiendo…")
        self._clear_log()

        thread = threading.Thread(
            target=self._run_conversion,
            args=(list(self.inputs), self.output_dir),
            daemon=True,
        )
        thread.start()

    def _run_conversion(self, inputs: list[Path], output_dir: Path) -> None:
        """Corre en un hilo de fondo. Nunca toca widgets directamente."""
        results: list[ConversionResult] = []
        try:
            for input_path in inputs:
                results.extend(convert_path(input_path, output_dir))
        except (FileNotFoundError, ConversionError) as exc:
            self.root.after(0, self._on_error, str(exc))
            return
        except Exception as exc:  # nunca dejar que un fallo tumbe la app
            self.root.after(0, self._on_error, f"Error inesperado: {exc}")
            return

        self.root.after(0, self._on_done, results)

    def _on_done(self, results: list[ConversionResult]) -> None:
        ok = [r for r in results if r.ok]
        failed = [r for r in results if not r.ok]

        for result in ok:
            self._append_log(f"OK    {result.source}  ->  {result.output}")
        for result in failed:
            self._append_log(f"FALLO {result.source}: {result.error}")

        if not results:
            self._append_log("No se encontraron archivos soportados.")

        self.summary_var.set(f"Terminado: {len(ok)} convertidos / {len(failed)} errores.")
        self.convert_btn.configure(state="normal")

    def _on_error(self, message: str) -> None:
        messagebox.showerror("Error de conversión", message)
        self.summary_var.set("La conversión falló.")
        self.convert_btn.configure(state="normal")


def main() -> int:
    root = tk.Tk()
    App(root)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
