# STANDARDS.md

# Estándares de desarrollo

Este documento define las convenciones obligatorias del proyecto para mantener el código claro, consistente y fácil de mantener.

---

## Objetivo

Todo cambio debe seguir estos estándares para evitar:
- duplicación de lógica,
- inconsistencias de estilo,
- arquitectura confusa,
- errores difíciles de depurar,
- problemas al empaquetar la app.

---

## Principios generales

- Priorizar claridad sobre sofisticación.
- Preferir soluciones simples y explícitas.
- Mantener cada archivo con una responsabilidad concreta.
- Evitar la lógica duplicada.
- No introducir dependencias sin una razón clara.
- No mezclar UI, negocio y acceso a archivos en el mismo módulo.

---

## Convenciones de nombres

### Archivos y módulos
- Usar `snake_case.py`.
- El nombre del archivo debe reflejar su responsabilidad.

Ejemplos:
- `download_service.py`
- `video_info_service.py`
- `file_utils.py`

### Clases
- Usar `PascalCase`.

Ejemplos:
- `DownloadService`
- `VideoInfoController`
- `AppConfig`

### Funciones y variables
- Usar `snake_case`.

Ejemplos:
- `get_video_info`
- `download_video`
- `output_path`

### Constantes
- Usar `UPPER_CASE`.

Ejemplos:
- `DEFAULT_PORT`
- `MAX_RETRIES`
- `DOWNLOAD_FOLDER`

---

## Estructura de módulos

Cada módulo debe tener una sola responsabilidad principal.

Ejemplos:
- `controllers/`: coordinación de requests.
- `services/`: lógica de negocio.
- `utils/`: helpers reutilizables.
- `config/`: configuración.
- `templates/` y `static/`: frontend.

No mezclar responsabilidades entre capas.

---

## Estilo de código

- Escribir código legible por encima de código “ingenioso”.
- Preferir funciones cortas.
- Evitar bloques demasiado largos.
- Mantener nombres descriptivos.
- Agregar comentarios solo cuando aporten contexto real.
- No comentar lo obvio.

---

## Lógica de negocio

- Toda lógica de descarga debe vivir en servicios.
- Toda validación reutilizable debe ir a utilidades o schemas.
- Todo acceso a archivos debe pasar por una capa de filesystem/file service.
- El frontend nunca debe contener lógica crítica de descarga.

---

## Manejo de errores

- No lanzar excepciones crudas hacia arriba sin necesidad.
- Traducir errores técnicos a mensajes claros.
- Usar errores de dominio cuando aplique.
- Mostrar mensajes pensados para el usuario final.
- Nunca exponer stack traces en la UI.

Ejemplos de errores de dominio:
- `InvalidUrlError`
- `DownloadFailedError`
- `FormatNotFoundError`
- `ConversionFailedError`

---

## Validación de datos

- Validar siempre la entrada del usuario.
- No confiar en datos del frontend.
- No asumir que una URL es válida.
- No asumir que una ruta existe.
- No asumir que `ffmpeg` está instalado.

---

## Acceso al sistema de archivos

- No escribir archivos directamente desde cualquier módulo.
- Centralizar nombres, rutas y limpieza en una sola capa.
- Sanitizar nombres de archivo.
- Evitar sobrescritura accidental.
- Resolver rutas relativas de forma compatible con Python y con PyInstaller.

---

## Dependencias

Antes de agregar una dependencia, preguntarse:
- ¿resuelve un problema real?
- ¿puede resolverse con la biblioteca estándar?
- ¿afecta al empaquetado?
- ¿complica el mantenimiento?

Si no es necesaria, no agregarla.

---

## Configuración

- No hardcodear puertos, rutas o timeouts en múltiples lugares.
- Centralizar configuración en un único punto.
- Usar valores por defecto claros.
- Permitir override solo cuando aporte valor.

---

## Frontend

- Mantener la UI simple.
- Usar componentes reutilizables.
- No duplicar markup si puede evitarse.
- Mantener mensajes cortos y claros.
- No esconder estados importantes al usuario.

---

## Logging

- Usar logs útiles, no ruidosos.
- Diferenciar INFO, WARNING y ERROR.
- No usar `print()` para depuración permanente.
- No saturar la consola con mensajes irrelevantes.

---

## Comentarios y documentación interna

- Documentar decisiones, no cada línea.
- Si una función es obvia, no necesita comentario.
- Si una decisión es importante o inesperada, sí debe quedar registrada.

---

## Formato de cambios

Antes de modificar código:
1. identificar el archivo correcto,
2. tocar el mínimo necesario,
3. conservar coherencia con el resto del proyecto,
4. verificar que no rompa el flujo principal.

---

## Criterio de calidad

Un cambio está bien hecho si:
- cumple su objetivo,
- no introduce duplicación,
- respeta la arquitectura,
- se puede entender rápido,
- no rompe empaquetado ni ejecución local.

---

## Regla final

Si un cambio hace el proyecto más complejo sin mejorar el MVP, no debe aplicarse.