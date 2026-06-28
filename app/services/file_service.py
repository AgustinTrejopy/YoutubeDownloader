"""FileService: unico punto de acceso a disco para descargas.

Resuelve carpeta de salida, evita sobrescritura y abre carpetas en el SO.
Ningun otro modulo debe escribir archivos de descarga directamente.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from app.config.settings import config
from app.core.logging import get_logger
from app.models.errors import PermissionDeniedError
from app.utils.file_utils import sanitize_filename

log = get_logger(__name__)


class FileService:
    def resolve_output_folder(self, folder: str | None) -> Path:
        """Devuelve la carpeta de salida, creandola si hace falta.

        Si ``folder`` es vacio o None usa la carpeta de descargas por defecto.
        """
        target = Path(folder).expanduser() if folder else config.download_folder
        try:
            target.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            raise PermissionDeniedError() from exc
        return target

    def unique_path(self, folder: Path, name: str, extension: str) -> Path:
        """Construye una ruta evitando sobrescribir archivos existentes."""
        safe = sanitize_filename(name)
        ext = extension.lstrip(".")
        candidate = folder / f"{safe}.{ext}"
        counter = 1
        while candidate.exists():
            candidate = folder / f"{safe} ({counter}).{ext}"
            counter += 1
        return candidate

    def open_folder(self, path: str | Path | None) -> None:
        """Abre la carpeta contenedora del archivo (o la carpeta misma) en el SO."""
        target = Path(path).expanduser() if path else config.download_folder
        folder = target if target.is_dir() else target.parent
        if not folder.exists():
            raise PermissionDeniedError("La carpeta no existe.")
        try:
            if sys.platform.startswith("win"):
                os.startfile(str(folder))  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                subprocess.run(["open", str(folder)], check=False)
            else:
                subprocess.run(["xdg-open", str(folder)], check=False)
        except OSError as exc:
            log.warning("No se pudo abrir la carpeta: %s", exc)
            raise PermissionDeniedError("No se pudo abrir la carpeta.") from exc
