"""Endpoints HTTP. Validan, delegan en el controller y devuelven respuestas.

No contienen logica de negocio. Los errores de dominio se transforman en
respuestas JSON con mensaje apto para el usuario (nunca stack traces).
"""
from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.controllers.download_controller import controller
from app.core.paths import resource_path
from app.models.errors import DomainError
from app.schemas.models import (
    AnalyzeRequest,
    DownloadRequest,
    DownloadStarted,
    OpenFolderRequest,
    ProgressInfo,
    VideoInfo,
)

router = APIRouter()
templates = Jinja2Templates(directory=str(resource_path("templates")))


def _domain_error(exc: DomainError) -> HTTPException:
    return HTTPException(
        status_code=400,
        detail={"error": type(exc).__name__, "message": exc.message},
    )


@router.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request, "index.html")


@router.post("/analyze", response_model=VideoInfo)
def analyze(payload: AnalyzeRequest) -> VideoInfo:
    try:
        return controller.analyze(payload.url)
    except DomainError as exc:
        raise _domain_error(exc) from exc


@router.post("/download", response_model=DownloadStarted)
def download(payload: DownloadRequest) -> DownloadStarted:
    try:
        return controller.start_download(payload)
    except DomainError as exc:
        raise _domain_error(exc) from exc


@router.get("/status/{job_id}", response_model=ProgressInfo)
def status(job_id: str) -> ProgressInfo:
    info = controller.get_status(job_id)
    if info is None:
        raise HTTPException(
            status_code=404,
            detail={"error": "JobNotFound", "message": "Descarga no encontrada."},
        )
    return info


@router.post("/open-folder")
def open_folder(payload: OpenFolderRequest) -> dict:
    try:
        controller.open_folder(payload)
        return {"ok": True}
    except DomainError as exc:
        raise _domain_error(exc) from exc
