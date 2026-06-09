# -*- mode: python ; coding: utf-8 -*-
"""Spec de PyInstaller para la GUI de file-to-markdown.

Recolecta de forma explícita los submódulos, datos y binarios de las librerías
que PyInstaller no siempre detecta solo: pymupdf (fitz), pandas, openpyxl,
python-docx (docx) y markdownify (con bs4). Build: pyinstaller file-to-markdown-gui.spec
"""

from PyInstaller.utils.hooks import (
    collect_data_files,
    collect_dynamic_libs,
    collect_submodules,
)

hiddenimports = []
datas = []
binaries = []

for pkg in ("fitz", "pymupdf", "pandas", "openpyxl", "docx", "markdownify", "bs4"):
    hiddenimports += collect_submodules(pkg)

# python-docx incluye plantillas .xml de datos; markdownify/bs4 nada binario.
for pkg in ("docx", "openpyxl"):
    datas += collect_data_files(pkg)

# pymupdf trae librerías nativas (.pyd/.dll) que deben empaquetarse.
for pkg in ("fitz", "pymupdf"):
    binaries += collect_dynamic_libs(pkg)

a = Analysis(
    ["run_gui.py"],
    pathex=["src"],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="file-to-markdown-gui",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
