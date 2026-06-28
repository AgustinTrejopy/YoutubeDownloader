# RELEASE.md

# Proceso de build y liberación

Este documento define cómo preparar, empaquetar y validar el proyecto antes de distribuirlo como ejecutable.

---

## Objetivo

Entregar una versión local usable como producto de escritorio:
- simple de ejecutar,
- estable,
- con apertura automática del navegador,
- empaquetada en `.exe`,
- lista para uso sin abrir terminal.

---

## Alcance de release

Una release incluye:
- backend funcionando,
- frontend accesible en localhost,
- descarga de MP3 y MP4 operativa,
- empaquetado con PyInstaller o herramienta equivalente,
- documentación mínima de uso,
- verificación final de arranque.

---

## Requisitos previos

Antes de generar una release:
- el flujo principal debe funcionar,
- las pruebas mínimas deben pasar,
- el proyecto no debe tener errores críticos,
- `ffmpeg` debe estar disponible o documentado correctamente,
- las rutas deben funcionar tanto en desarrollo como en build.

---

## Preparación del entorno

Verificar:
- versión de Python,
- dependencias instaladas,
- `yt-dlp` disponible,
- `ffmpeg` accesible,
- permisos de escritura en la carpeta de salida.

---

## Build de desarrollo

Antes del `.exe`, validar ejecución normal con Python.

Comprobaciones:
- el servidor inicia,
- la app abre en el navegador,
- la página principal carga,
- la descarga funciona,
- la conversión funciona.

---

## Empaquetado

Usar una estrategia compatible con Windows y con ejecución local.

El ejecutable debe:
- iniciar la app,
- abrir el navegador automáticamente,
- usar rutas correctas al correr desde build,
- cerrar limpio al finalizar.

---

## Rutas y assets

Durante el empaquetado:
- resolver rutas relativas de forma robusta,
- no depender de paths absolutos,
- incluir templates, static files y assets necesarios,
- verificar que el build encuentre todo correctamente.

---

## Dependencia de `ffmpeg`

`ffmpeg` es parte crítica del flujo de conversión.

La release debe contemplar una de estas opciones:
- documentar su instalación,
- incluirlo de forma compatible,
- o validar su presencia al inicio y mostrar un error claro si falta.

No dejar este punto ambiguo.

---

## Nombre del ejecutable

El ejecutable debe tener un nombre claro y fácil de reconocer.

Ejemplo:
- `YouTubeDownloader.exe`

Si se generan varias variantes, documentar cuál es la estable.

---

## Flujo de release recomendado

1. Confirmar que el MVP funciona.
2. Ejecutar pruebas mínimas.
3. Generar build limpio.
4. Probar el ejecutable.
5. Verificar apertura automática del navegador.
6. Validar descarga real.
7. Confirmar cierre limpio.
8. Documentar observaciones.
9. Publicar o guardar el artefacto final.

---

## Checklist de release

### Funcionalidad
- la app abre;
- la UI carga;
- la URL se analiza;
- MP3 descarga;
- MP4 descarga;
- los errores se muestran bien.

### Empaquetado
- el `.exe` arranca;
- los assets cargan;
- las rutas funcionan;
- el navegador se abre solo;
- el cierre no deja procesos colgados.

### Compatibilidad
- funciona en Windows;
- no depende de la terminal para el usuario final;
- no requiere configuración manual excesiva.

---

## Versionado

Usar versionado claro.

Ejemplo:
- `v0.1.0` para MVP inicial,
- `v0.1.1` para correcciones,
- `v1.0.0` cuando el flujo esté estable.

---

## Criterio de release estable

Una release es estable si:
- funciona sin intervención técnica,
- el ejecutable abre la webapp,
- las descargas operan correctamente,
- no existen errores críticos conocidos,
- la experiencia es comprensible para un usuario no técnico.

---

## Errores de release

Si el build falla:
- identificar la causa,
- corregirla,
- volver a generar el paquete,
- volver a ejecutar la validación.

No publicar una release con problemas conocidos en el flujo principal.

---

## Documentación de release

Toda release importante debe dejar registro de:
- versión,
- cambios principales,
- problemas resueltos,
- dependencias relevantes,
- notas de empaquetado.

---

## Regla final

La release no termina cuando el proyecto compila.
Termina cuando el usuario puede abrirlo y usarlo sin ayuda técnica.