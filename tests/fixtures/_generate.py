"""Genera las fixtures binarias (PDF, DOCX, XLSX) usadas por los tests.

Se ejecuta una sola vez para crear los archivos; no forma parte de la suite.
Uso: python tests/fixtures/_generate.py
"""

from pathlib import Path

import docx
import fitz
import pandas as pd

HERE = Path(__file__).parent


def make_pdf() -> None:
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Informe de ejemplo\n\nPrimera linea de contenido.")
    page2 = doc.new_page()
    page2.insert_text((72, 72), "Segunda pagina con mas texto.")
    doc.save(HERE / "sample.pdf")
    doc.close()


def make_docx() -> None:
    document = docx.Document()
    document.add_heading("Titulo del documento", level=1)
    document.add_paragraph("Parrafo introductorio del documento.")
    document.add_heading("Seccion uno", level=2)
    document.add_paragraph("Contenido de la seccion uno.")
    document.save(HERE / "sample.docx")


def make_xlsx() -> None:
    ventas = pd.DataFrame({"producto": ["Teclado", "Mouse"], "unidades": [10, 25]})
    regiones = pd.DataFrame({"region": ["Andina", "Caribe"], "total": [100, 80]})
    with pd.ExcelWriter(HERE / "sample.xlsx") as writer:
        ventas.to_excel(writer, sheet_name="Ventas", index=False)
        regiones.to_excel(writer, sheet_name="Regiones", index=False)


if __name__ == "__main__":
    make_pdf()
    make_docx()
    make_xlsx()
    print("Fixtures generadas en", HERE)
