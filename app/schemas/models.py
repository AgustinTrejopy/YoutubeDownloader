"""Schemas pydantic para la comunicacion frontend <-> backend.

Modelos pequenos y explicitos (ARCHITECTURE.md: VideoInfo, DownloadRequest,
DownloadResult, ProgressInfo, ErrorResponse).
"""
from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class MediaType(str, Enum):
    video = "video"
    audio = "audio"


class JobState(str, Enum):
    queued = "queued"
    downloading = "downloading"
    converting = "converting"
    done = "done"
    error = "error"


class AnalyzeRequest(BaseModel):
    url: str


class VideoQuality(BaseModel):
    """Una calidad de video disponible (altura en px)."""

    height: int
    label: str  # p.ej. "1080p"


class VideoInfo(BaseModel):
    title: str
    channel: str | None = None
    duration: int | None = None  # segundos
    thumbnail: str | None = None
    video_qualities: list[VideoQuality] = Field(default_factory=list)
    audio_bitrates: list[int] = Field(default_factory=list)  # kbps
    ffmpeg_available: bool = True


class DownloadRequest(BaseModel):
    url: str
    media_type: MediaType
    quality: int  # altura px para video, bitrate kbps para audio
    output_folder: str | None = None  # opcional; default = config.download_folder


class DownloadStarted(BaseModel):
    job_id: str


class ProgressInfo(BaseModel):
    job_id: str
    state: JobState
    percent: float = 0.0
    speed: str | None = None  # ej "1.2MiB/s"
    eta: str | None = None  # ej "00:12"
    downloaded: str | None = None  # ej "3.4MiB"
    message: str | None = None
    file_path: str | None = None  # disponible cuando state == done


class OpenFolderRequest(BaseModel):
    path: str | None = None  # archivo o carpeta; default = carpeta de descargas


class ErrorResponse(BaseModel):
    error: str  # nombre del error de dominio
    message: str  # mensaje apto para el usuario
