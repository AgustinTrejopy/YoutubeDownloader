"""ConversionService: configura yt-dlp/ffmpeg para producir MP4 o MP3.

No descarga ni guarda por su cuenta: solo arma las opciones que el
DownloadService entrega a yt-dlp, y verifica la disponibilidad de ffmpeg.
"""
from __future__ import annotations

import os
import shutil
from functools import lru_cache
from pathlib import Path

from app.schemas.models import MediaType

# Extension final segun tipo de salida.
OUTPUT_EXTENSION = {MediaType.video: "mp4", MediaType.audio: "mp3"}


def _winget_dirs() -> list[Path]:
    """Carpetas donde winget instala los binarios de Gyan.FFmpeg."""
    local = os.environ.get("LOCALAPPDATA")
    if not local:
        return []
    base = Path(local) / "Microsoft" / "WinGet" / "Packages"
    if not base.exists():
        return []
    # ...Gyan.FFmpeg_*/ffmpeg-*-full_build/bin/ffmpeg.exe
    return list(base.glob("Gyan.FFmpeg_*/*/bin"))


@lru_cache(maxsize=1)
def find_ffmpeg() -> Path | None:
    """Ruta a ffmpeg.exe buscando en PATH y luego en ubicaciones conocidas.

    No depende de que el PATH este actualizado en la sesion actual, lo que
    evita el caso tipico de "instale ffmpeg pero la terminal no lo ve".
    """
    on_path = shutil.which("ffmpeg")
    if on_path:
        return Path(on_path)
    candidates: list[Path] = []
    candidates += _winget_dirs()
    program_files = os.environ.get("ProgramFiles")
    if program_files:
        candidates += list(Path(program_files).glob("ffmpeg*/bin"))
    for bin_dir in candidates:
        exe = bin_dir / "ffmpeg.exe"
        if exe.exists():
            return exe
    return None


def ffmpeg_dir() -> str | None:
    """Carpeta que contiene ffmpeg, para pasarla a yt-dlp (ffmpeg_location)."""
    exe = find_ffmpeg()
    return str(exe.parent) if exe else None


def ffmpeg_available() -> bool:
    """True si se encontro ffmpeg (en PATH o en una ubicacion conocida)."""
    return find_ffmpeg() is not None


def build_format_options(media_type: MediaType, quality: int) -> dict:
    """Opciones de yt-dlp para formato/postproceso segun tipo y calidad.

    - video: selecciona <= altura pedida y fuerza contenedor mp4.
    - audio: extrae audio y convierte a mp3 al bitrate pedido.
    """
    if media_type == MediaType.video:
        return {
            "format": (
                f"bestvideo[height<={quality}][ext=mp4]+bestaudio[ext=m4a]/"
                f"bestvideo[height<={quality}]+bestaudio/"
                f"best[height<={quality}]/best"
            ),
            "merge_output_format": "mp4",
        }
    return {
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": str(quality),
            }
        ],
    }


def needs_ffmpeg(media_type: MediaType) -> bool:
    """MP3 siempre requiere ffmpeg; MP4 lo requiere para unir video+audio."""
    return True
