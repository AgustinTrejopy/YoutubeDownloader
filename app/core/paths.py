"""Resolucion robusta de rutas.

Funciona igual ejecutando desde Python o desde un build de PyInstaller.
Es el unico lugar que decide donde viven los recursos y la carpeta de salida.
"""
from __future__ import annotations

import sys
from pathlib import Path


def base_dir() -> Path:
    """Directorio base de la aplicacion.

    - En PyInstaller, los recursos empaquetados viven en ``sys._MEIPASS``.
    - En ejecucion normal, es la raiz del proyecto (dos niveles sobre este archivo).
    """
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        return Path(meipass)
    return Path(__file__).resolve().parents[2]


def app_dir() -> Path:
    """Carpeta ``app/`` con templates y static."""
    return base_dir() / "app"


def runtime_dir() -> Path:
    """Carpeta donde escribir datos en tiempo de ejecucion.

    Junto al ejecutable cuando esta empaquetado; junto al proyecto en desarrollo.
    """
    if getattr(sys, "_MEIPASS", None):
        return Path(sys.executable).resolve().parent
    return base_dir()


def resource_path(*parts: str) -> Path:
    """Ruta a un recurso interno (templates, static)."""
    return app_dir().joinpath(*parts)
