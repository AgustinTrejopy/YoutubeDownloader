"""DownloadService: descarga en segundo plano y expone progreso.

Mantiene un registro en memoria {job_id: ProgressInfo} protegido por lock.
Usa yt-dlp con las opciones de ConversionService. No accede a disco salvo
a traves de FileService. Traduce fallos a errores de dominio.
"""
from __future__ import annotations

import threading
import uuid
from pathlib import Path

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

from app.core.logging import get_logger
from app.models.errors import (
    DomainError,
    DownloadFailedError,
    FfmpegMissingError,
    InvalidUrlError,
)
from app.schemas.models import (
    DownloadRequest,
    JobState,
    MediaType,
    ProgressInfo,
)
from app.services.conversion_service import (
    OUTPUT_EXTENSION,
    build_format_options,
    ffmpeg_available,
    ffmpeg_dir,
    needs_ffmpeg,
)
from app.services.file_service import FileService
from app.utils.url_utils import is_valid_youtube_url, normalize_url

log = get_logger(__name__)


class DownloadService:
    def __init__(self, file_service: FileService | None = None):
        self._files = file_service or FileService()
        self._jobs: dict[str, ProgressInfo] = {}
        self._lock = threading.Lock()

    # -- API publica ---------------------------------------------------------
    def start_download(self, req: DownloadRequest) -> str:
        url = normalize_url(req.url)
        if not is_valid_youtube_url(url):
            raise InvalidUrlError()
        if needs_ffmpeg(req.media_type) and not ffmpeg_available():
            raise FfmpegMissingError()

        folder = self._files.resolve_output_folder(req.output_folder)
        job_id = uuid.uuid4().hex
        self._set(ProgressInfo(job_id=job_id, state=JobState.queued))

        thread = threading.Thread(
            target=self._run, args=(job_id, url, req, folder), daemon=True
        )
        thread.start()
        return job_id

    def get_status(self, job_id: str) -> ProgressInfo | None:
        with self._lock:
            return self._jobs.get(job_id)

    # -- Interno -------------------------------------------------------------
    def _run(
        self, job_id: str, url: str, req: DownloadRequest, folder: Path
    ) -> None:
        ext = OUTPUT_EXTENSION[req.media_type]
        outtmpl = str(folder / "%(title)s [%(id)s].%(ext)s")
        opts = {
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "outtmpl": outtmpl,
            "progress_hooks": [lambda d: self._on_progress(job_id, d)],
            "postprocessor_hooks": [lambda d: self._on_postprocess(job_id, d)],
            **build_format_options(req.media_type, req.quality),
        }
        ffmpeg_path = ffmpeg_dir()
        if ffmpeg_path:
            opts["ffmpeg_location"] = ffmpeg_path
        try:
            with YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=True)
                base = Path(ydl.prepare_filename(info))
            final = base.with_suffix(f".{ext}")
            self._set(
                ProgressInfo(
                    job_id=job_id,
                    state=JobState.done,
                    percent=100.0,
                    message="Listo",
                    file_path=str(final),
                )
            )
            log.info("Descarga completa: %s", final.name)
        except DomainError as exc:
            self._fail(job_id, exc.message)
        except DownloadError as exc:
            log.warning("Fallo de descarga: %s", exc)
            self._fail(job_id, DownloadFailedError().message)
        except Exception as exc:  # noqa: BLE001 - red de seguridad
            log.error("Error inesperado en descarga: %s", exc)
            self._fail(job_id, DownloadFailedError().message)

    def _on_progress(self, job_id: str, d: dict) -> None:
        status = d.get("status")
        if status == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
            done = d.get("downloaded_bytes") or 0
            percent = (done / total * 100) if total else 0.0
            self._set(
                ProgressInfo(
                    job_id=job_id,
                    state=JobState.downloading,
                    percent=round(percent, 1),
                    speed=_human_speed(d.get("speed")),
                    eta=_human_eta(d.get("eta")),
                    downloaded=_human_size(done),
                    message="Descargando...",
                )
            )
        elif status == "finished":
            self._patch(job_id, percent=100.0, message="Procesando...")

    def _on_postprocess(self, job_id: str, d: dict) -> None:
        if d.get("status") == "started":
            self._patch(
                job_id, state=JobState.converting, message="Convirtiendo..."
            )

    # -- Registro de estado --------------------------------------------------
    def _set(self, info: ProgressInfo) -> None:
        with self._lock:
            self._jobs[info.job_id] = info

    def _patch(self, job_id: str, **changes) -> None:
        with self._lock:
            current = self._jobs.get(job_id)
            if current:
                self._jobs[job_id] = current.model_copy(update=changes)

    def _fail(self, job_id: str, message: str) -> None:
        self._set(
            ProgressInfo(job_id=job_id, state=JobState.error, message=message)
        )


# -- Formateo legible -------------------------------------------------------
def _human_size(num: float | None) -> str | None:
    if not num:
        return None
    value = float(num)
    for unit in ("B", "KiB", "MiB", "GiB"):
        if value < 1024:
            return f"{value:.1f}{unit}"
        value /= 1024
    return f"{value:.1f}TiB"


def _human_speed(num: float | None) -> str | None:
    size = _human_size(num)
    return f"{size}/s" if size else None


def _human_eta(seconds: int | None) -> str | None:
    if seconds is None:
        return None
    m, s = divmod(int(seconds), 60)
    return f"{m:02d}:{s:02d}"
