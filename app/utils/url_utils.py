"""Validacion y normalizacion de URLs de YouTube."""
from __future__ import annotations

import re
from urllib.parse import urlparse

# Hosts de YouTube aceptados.
_YOUTUBE_HOSTS = {
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtu.be",
}


def is_valid_youtube_url(url: str) -> bool:
    """True si ``url`` parece un enlace de YouTube valido.

    Rechaza cadenas vacias, texto no-URL y hosts no soportados.
    """
    if not url or not isinstance(url, str):
        return False
    candidate = url.strip()
    if not candidate:
        return False
    if not re.match(r"^https?://", candidate, re.IGNORECASE):
        return False
    try:
        parsed = urlparse(candidate)
    except ValueError:
        return False
    host = (parsed.netloc or "").lower()
    return host in _YOUTUBE_HOSTS


def normalize_url(url: str) -> str:
    """Limpia espacios alrededor de la URL."""
    return (url or "").strip()
