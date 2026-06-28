"""Helpers de nombres de archivo (sanitizacion)."""
from __future__ import annotations

import re

# Caracteres invalidos en nombres de archivo en Windows.
_INVALID = r'<>:"/\\|?*'
_INVALID_RE = re.compile(f"[{re.escape(_INVALID)}]")
_MAX_LEN = 150


def sanitize_filename(name: str, fallback: str = "download") -> str:
    """Convierte un titulo en un nombre de archivo seguro (sin extension).

    - Elimina caracteres invalidos.
    - Colapsa espacios.
    - Recorta longitud.
    - Evita nombres vacios o solo-puntos.
    """
    if not name:
        return fallback
    cleaned = _INVALID_RE.sub("", name)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    cleaned = cleaned.strip(". ")
    if not cleaned:
        return fallback
    return cleaned[:_MAX_LEN].strip()
