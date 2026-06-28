"""MetadataService: obtiene informacion del video sin descargarlo.

Devuelve un VideoInfo con titulo, canal, duracion, miniatura y las
calidades de video / bitrates de audio disponibles. No guarda archivos.
"""
from __future__ import annotations

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

from app.config.settings import AUDIO_BITRATES, VIDEO_HEIGHTS
from app.core.logging import get_logger
from app.models.errors import InvalidUrlError, VideoUnavailableError
from app.schemas.models import VideoInfo, VideoQuality
from app.services.conversion_service import ffmpeg_available
from app.utils.url_utils import is_valid_youtube_url, normalize_url

log = get_logger(__name__)


class MetadataService:
    def get_video_info(self, url: str) -> VideoInfo:
        url = normalize_url(url)
        if not is_valid_youtube_url(url):
            raise InvalidUrlError()

        opts = {
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "skip_download": True,
        }
        try:
            with YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=False)
        except DownloadError as exc:
            log.warning("No se pudo extraer metadata: %s", exc)
            raise VideoUnavailableError() from exc

        if info is None:
            raise VideoUnavailableError()

        return VideoInfo(
            title=info.get("title") or "Sin titulo",
            channel=info.get("uploader") or info.get("channel"),
            duration=info.get("duration"),
            thumbnail=info.get("thumbnail"),
            video_qualities=self._video_qualities(info.get("formats") or []),
            audio_bitrates=list(AUDIO_BITRATES),
            ffmpeg_available=ffmpeg_available(),
        )

    def _video_qualities(self, formats: list[dict]) -> list[VideoQuality]:
        """Alturas de video disponibles, filtradas a las que ofrece la UI."""
        heights = {
            f.get("height")
            for f in formats
            if f.get("vcodec") not in (None, "none") and f.get("height")
        }
        usable = sorted((h for h in heights if h in VIDEO_HEIGHTS), reverse=True)
        return [VideoQuality(height=h, label=f"{h}p") for h in usable]
