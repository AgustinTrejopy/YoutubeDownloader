"""Configuracion centralizada de la aplicacion.

Unico lugar donde viven puertos, carpetas, timeouts y limites.
Ningun otro modulo debe hardcodear estos valores.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from app.core.paths import runtime_dir

DEFAULT_PORT = 8000
DEFAULT_HOST = "127.0.0.1"

# Bitrates de audio (kbps) ofrecidos para MP3.
AUDIO_BITRATES = [320, 256, 192, 128]

# Alturas de video (px) que la UI puede ofrecer si estan disponibles.
VIDEO_HEIGHTS = [2160, 1440, 1080, 720, 480, 360, 240]


@dataclass(frozen=True)
class AppConfig:
    host: str = DEFAULT_HOST
    port: int = DEFAULT_PORT
    download_folder: Path = field(default_factory=lambda: runtime_dir() / "downloads")
    metadata_timeout: int = 30  # segundos para extraer info sin descargar
    open_browser: bool = True

    def ensure_download_folder(self) -> Path:
        self.download_folder.mkdir(parents=True, exist_ok=True)
        return self.download_folder


config = AppConfig()
