"""Punto de arranque de la app FastAPI.

Monta static, registra rutas, asegura la carpeta de descargas y, al correr
como script, levanta uvicorn y abre el navegador automaticamente.
"""
from __future__ import annotations

import threading
import webbrowser
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import router
from app.config.settings import config
from app.core.logging import get_logger
from app.core.paths import resource_path
from app.services.conversion_service import ffmpeg_available

log = get_logger(__name__)


@asynccontextmanager
async def _lifespan(app: FastAPI):
    log.info("Carpeta de descargas: %s", config.download_folder)
    if not ffmpeg_available():
        log.warning(
            "ffmpeg no encontrado: las conversiones MP3/MP4 fallaran "
            "hasta instalarlo."
        )
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="YouTube Downloader", version="0.1.0", lifespan=_lifespan)
    config.ensure_download_folder()
    app.mount(
        "/static",
        StaticFiles(directory=str(resource_path("static"))),
        name="static",
    )
    app.include_router(router)
    return app


app = create_app()


def _open_browser() -> None:
    webbrowser.open(f"http://{config.host}:{config.port}")


def run() -> None:
    import uvicorn

    if config.open_browser:
        threading.Timer(1.5, _open_browser).start()
    uvicorn.run(app, host=config.host, port=config.port, log_level="info")


if __name__ == "__main__":
    run()
