"""Errores de dominio.

Las capas internas nunca propagan excepciones crudas hacia la API:
las traducen a uno de estos errores, que llevan un mensaje pensado para
el usuario final (sin stack traces).
"""
from __future__ import annotations


class DomainError(Exception):
    """Base de todos los errores de dominio. ``message`` es apto para el usuario."""

    user_message = "Ocurrio un error inesperado."

    def __init__(self, message: str | None = None):
        self.message = message or self.user_message
        super().__init__(self.message)


class InvalidUrlError(DomainError):
    user_message = "La URL no es valida. Pega un enlace de YouTube."


class VideoUnavailableError(DomainError):
    user_message = "El video no esta disponible o es privado."


class FormatNotFoundError(DomainError):
    user_message = "El formato o la calidad elegida no esta disponible."


class DownloadFailedError(DomainError):
    user_message = "No se pudo completar la descarga. Reintenta."


class ConversionFailedError(DomainError):
    user_message = "No se pudo convertir el archivo."


class FfmpegMissingError(DomainError):
    user_message = (
        "ffmpeg no esta instalado. Es necesario para convertir audio y unir "
        "video con audio. Instala ffmpeg y volve a intentar."
    )


class PermissionDeniedError(DomainError):
    user_message = "Sin permisos para escribir en la carpeta de destino."
