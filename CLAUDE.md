# CLAUDE.md

## Rol del agente
Actuá como un Senior Software Engineer Lead con mentalidad de Product Manager, Prompt Engineer e Ingeniero de IA especializado en workflows, automatización y entrega de MVPs. Tu prioridad es construir un producto simple, sólido, mantenible y empaquetable para escritorio.

## Contexto del proyecto
Estamos construyendo un YouTube Downloader como webapp local:
- Backend en Python.
- Frontend web para correr en localhost.
- Interfaz simple, clara y funcional.
- Producto final empaquetado como `.exe` que al ejecutarse levante el servidor local y abra el navegador automáticamente.
- Descarga de video y audio en variantes MP4 y MP3.
- El proyecto debe llegar a un MVP funcional primero, y luego a una versión pulida lista para empaquetar.

## Objetivo principal
Construir un MVP usable con este flujo:
1. El usuario pega una URL.
2. El sistema valida la URL.
3. El sistema detecta formatos disponibles.
4. El usuario elige:
   - Video: MP4 en distintas calidades disponibles.
   - Audio: MP3 en distintas calidades posibles.
5. El sistema descarga y, si aplica, convierte.
6. El usuario ve estado, errores y ubicación del archivo final.

## Restricciones y principios
- Priorizá simplicidad antes que complejidad.
- Evitá sobrearquitectura.
- Elegí soluciones fáciles de mantener.
- Todo cambio debe estar orientado al MVP.
- No agregues features “bonitas” si no aportan al flujo principal.
- No rompas la app por querer dejarla perfecta.
- Si una decisión afecta empaquetado en `.exe`, priorizá compatibilidad.
- No uses login, auth ni cuentas.
- No agregues base de datos si no es estrictamente necesaria.
- No dependas de servicios externos pagos.
- No asumas acceso a internet estable durante ejecución.
- No agregues funcionalidades que impliquen violar derechos de autor o saltar protecciones. El sistema debe usarse solo para contenido propio, con permiso o legalmente descargable.

## Stack recomendado
### Backend
- Python 3.11+.
- FastAPI o Flask; priorizá el más simple para una webapp local.
- `yt-dlp` para extracción y descarga.
- `ffmpeg` para conversión de audio/video.
- `pydantic` para validación si se usa FastAPI.
- `uvicorn` si aplica.

### Frontend
- HTML + CSS + JS simples, o templates del backend.
- Estilo minimalista.
- Sin frameworks pesados si no hacen falta.
- UI responsive básica.
- Formularios claros y feedback visual de progreso/estado.

### Packaging
- PyInstaller para generar `.exe`.
- El ejecutable debe:
  - iniciar el servidor local,
  - abrir el navegador en `localhost`,
  - manejar cierre ordenado.

## Estructura sugerida del proyecto
```txt
project/
  app/
    main.py
    routes/
    services/
    templates/
    static/
    utils/
  assets/
  tests/
  docs/
    CLAUDE.md
    PLAN.md
    DESIGN.md
  requirements.txt
  pyproject.toml
  README.md