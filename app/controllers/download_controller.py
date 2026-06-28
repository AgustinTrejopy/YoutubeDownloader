"""DownloadController: coordina requests de la API con los servicios.

No contiene logica pesada: delega en los servicios y traduce errores de
dominio a respuestas claras para la API.
"""
from __future__ import annotations

from app.models.errors import DomainError
from app.schemas.models import (
    DownloadRequest,
    DownloadStarted,
    OpenFolderRequest,
    ProgressInfo,
    VideoInfo,
)
from app.services.download_service import DownloadService
from app.services.file_service import FileService
from app.services.metadata_service import MetadataService


class DownloadController:
    def __init__(self) -> None:
        self._metadata = MetadataService()
        self._files = FileService()
        self._downloads = DownloadService(self._files)

    def analyze(self, url: str) -> VideoInfo:
        return self._metadata.get_video_info(url)

    def start_download(self, req: DownloadRequest) -> DownloadStarted:
        job_id = self._downloads.start_download(req)
        return DownloadStarted(job_id=job_id)

    def get_status(self, job_id: str) -> ProgressInfo | None:
        return self._downloads.get_status(job_id)

    def open_folder(self, req: OpenFolderRequest) -> None:
        self._files.open_folder(req.path)


# Instancia compartida (mantiene el registro de jobs en memoria).
controller = DownloadController()

# Reexport para que la capa API maneje un unico tipo de error.
__all__ = ["controller", "DownloadController", "DomainError"]
