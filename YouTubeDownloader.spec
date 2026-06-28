# -*- mode: python ; coding: utf-8 -*-
"""Spec de PyInstaller para empaquetar la app como un unico .exe.

Incluye templates y static, y recolecta los modulos/datos de uvicorn y yt-dlp
(que se cargan de forma dinamica y PyInstaller no detecta solo).
"""
from PyInstaller.utils.hooks import collect_all

datas = [
    ("app/templates", "app/templates"),
    ("app/static", "app/static"),
]
binaries = []
hiddenimports = []

# Paquetes con carga dinamica que requieren recoleccion explicita.
for pkg in ("uvicorn", "yt_dlp"):
    pkg_datas, pkg_binaries, pkg_hidden = collect_all(pkg)
    datas += pkg_datas
    binaries += pkg_binaries
    hiddenimports += pkg_hidden

a = Analysis(
    ["run.py"],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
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
    name="YouTubeDownloader",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
)
