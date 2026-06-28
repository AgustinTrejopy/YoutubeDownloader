# YouTube Downloader

Web app local para descargar video (MP4) y audio (MP3) de YouTube. Corre en
`localhost`, con una interfaz simple: pegar URL → analizar → elegir formato y
calidad → descargar.

> Uso responsable: descarga unicamente contenido propio, con permiso o
> legalmente descargable.

## Requisitos

- Python 3.11+
- [ffmpeg](https://ffmpeg.org/download.html) en el `PATH` (necesario para MP3 y
  para unir video+audio en MP4). Si falta, la app arranca igual pero las
  descargas avisan con un error claro.

## Instalacion

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Verificar ffmpeg:

```bash
ffmpeg -version
```

## Ejecucion

```bash
python -m app.main
```

Esto levanta el servidor en `http://127.0.0.1:8000` y abre el navegador
automaticamente. Tambien podes usar:

```bash
uvicorn app.main:app --reload
```

Los archivos se guardan en la carpeta `downloads/` por defecto. Podes indicar
otra carpeta en el campo "Carpeta de destino".

## Tests

```bash
pytest
```

## Estructura

- `app/api/` — endpoints HTTP.
- `app/controllers/` — coordinacion de requests.
- `app/services/` — logica (metadata, descarga, conversion, filesystem).
- `app/schemas/` — modelos pydantic.
- `app/utils/` — helpers (validacion de URL, nombres).
- `app/config/`, `app/core/` — configuracion y utilidades de arranque.
- `app/templates/`, `app/static/` — frontend.
- `docs/` — documentacion de producto e ingenieria.

## Empaquetado (.exe)

Para generar el ejecutable de escritorio con PyInstaller:

```powershell
pip install pyinstaller
python -m PyInstaller --noconfirm --clean YouTubeDownloader.spec
```

El resultado queda en `dist\YouTubeDownloader.exe` (un unico archivo). Al
ejecutarlo levanta el servidor local y abre el navegador automaticamente. Los
archivos descargados se guardan en una carpeta `downloads\` junto al `.exe`.

> El `.exe` **no incluye ffmpeg**. La maquina donde se ejecute debe tener
> ffmpeg instalado (la app lo busca en el PATH y en la instalacion de winget).
> Si falta, la app abre igual pero avisa con un error claro al descargar.

## Estado

MVP web local empaquetable (Fases 1–7 del plan).
