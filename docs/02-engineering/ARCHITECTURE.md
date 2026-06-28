# ARCHITECTURE.md

# YouTube Downloader

## Software Architecture

Version: 1.0

---

# Objetivo

Este documento define la arquitectura técnica del proyecto.

Debe servir como la fuente de verdad para cualquier decisión de ingeniería.

Si existe una duda técnica y no está documentada, Claude debe elegir la opción que mejor respete esta arquitectura.

---

# Filosofía

Este proyecto prioriza:

* simplicidad
* mantenibilidad
* bajo acoplamiento
* alta cohesión
* facilidad de testing
* facilidad de empaquetado
* escalabilidad progresiva

No buscamos una arquitectura enterprise.

Buscamos una arquitectura limpia.

---

# Principios

## Single Responsibility

Cada módulo debe tener una única responsabilidad.

---

## Separation of Concerns

Nunca mezclar:

* UI
* lógica de negocio
* acceso al sistema operativo
* configuración
* utilidades

---

## Dependency Direction

Las capas superiores nunca deben depender de implementaciones concretas.

Siempre depender de interfaces simples.

---

## Simplicidad

Si existen dos soluciones:

* elegir la más simple
* elegir la más fácil de entender
* elegir la más fácil de mantener

---

# Arquitectura general

```text
Frontend

↓

HTTP

↓

API

↓

Controllers

↓

Services

↓

Download Engine

↓

yt-dlp

↓

ffmpeg

↓

Filesystem
```

---

# Estructura del proyecto

```text
youtube-downloader/

│

├── app/

│ ├── api/

│ ├── controllers/

│ ├── services/

│ ├── models/

│ ├── schemas/

│ ├── utils/

│ ├── templates/

│ ├── static/

│ ├── config/

│ ├── core/

│ └── main.py

│

├── downloads/

├── tests/

├── docs/

├── scripts/

├── assets/

├── build/

├── requirements.txt

├── pyproject.toml

└── README.md
```

---

# Capas

## Frontend

Responsabilidades

* renderizar interfaz
* enviar requests
* mostrar progreso
* mostrar errores

Nunca:

* descargar videos
* convertir archivos
* acceder al disco

---

## API

Responsabilidades

* exponer endpoints
* validar requests
* devolver respuestas

Nunca:

* lógica de negocio

---

## Controllers

Responsabilidades

* coordinar requests
* llamar servicios
* devolver respuestas

Nunca:

* lógica pesada

---

## Services

Aquí vive toda la lógica.

Ejemplos

DownloadService

VideoInfoService

ConversionService

FileService

SettingsService

---

## Utils

Solo funciones reutilizables.

Ejemplo

* validaciones
* helpers
* parsers
* fechas

Nunca lógica de negocio.

---

## Config

Toda configuración centralizada.

Ejemplos

Puerto

Carpeta de descargas

Timeouts

Límites

Feature flags

---

## Core

Infraestructura compartida.

Ejemplo

App startup

Dependency injection

Logging

Eventos

Lifecycle

---

# Servicios

## DownloadService

Responsable de:

* descargar
* cancelar
* obtener progreso

No convierte.

---

## ConversionService

Responsable de:

* MP3
* MP4
* ffmpeg

No descarga.

---

## MetadataService

Responsable de:

* título
* thumbnail
* duración
* formatos

No guarda archivos.

---

## FileService

Responsable de:

* rutas
* nombres
* carpetas
* limpieza

Nunca descarga.

---

## SettingsService

Responsable de:

* leer configuración
* guardar configuración

---

# Flujo

Usuario

↓

Frontend

↓

API

↓

Controller

↓

Service

↓

yt-dlp

↓

ffmpeg

↓

Filesystem

↓

Respuesta

↓

Frontend

---

# Modelos

Mantener modelos pequeños.

Ejemplo

VideoInfo

DownloadRequest

DownloadResult

ProgressInfo

AppSettings

ErrorResponse

---

# Manejo de errores

Nunca propagar excepciones crudas.

Siempre transformar en errores de dominio.

Ejemplo

VideoUnavailable

InvalidUrl

FormatNotFound

DownloadFailed

ConversionFailed

PermissionDenied

---

# Logging

Tres niveles.

INFO

WARNING

ERROR

Nunca imprimir logs innecesarios.

No usar print() para depuración permanente.

---

# Configuración

Toda configuración debe salir de un único lugar.

No hardcodear:

* puertos
* rutas
* carpetas
* tamaños
* timeout

---

# Dependencias

Las dependencias deben apuntar hacia el centro.

Nunca:

Frontend → yt-dlp

Frontend → ffmpeg

Controllers → Sistema Operativo

---

# Estado de la aplicación

Separar claramente:

Estado de UI

Estado de descarga

Estado de conversión

Estado global

Nunca mezclar.

---

# Gestión de archivos

Todos los archivos descargados deben pasar por FileService.

Nunca escribir directamente desde otros módulos.

---

# Convenciones de nombres

Clases

PascalCase

Funciones

snake_case

Variables

snake_case

Constantes

UPPER_CASE

Archivos

snake_case.py

---

# Organización del código

Máximo recomendado:

300 líneas por archivo.

Si supera ese tamaño:

evaluar dividir responsabilidades.

---

# Testing

Tipos

Unitarios

Integración

Smoke Test

Prioridad

1.

Servicios

2.

API

3.

Utilidades

4.

Frontend

---

# Rendimiento

No optimizar antes de tiempo.

Optimizar únicamente cuando:

* exista evidencia
* exista cuello de botella

---

# Seguridad

Validar toda entrada.

Sanitizar rutas.

Nunca ejecutar comandos construidos por el usuario.

Nunca confiar en parámetros del frontend.

No sobrescribir archivos sin confirmación lógica.

---

# Empaquetado

El código debe poder ejecutarse igual:

* desde Python
* desde PyInstaller

No asumir rutas absolutas.

Siempre resolver rutas relativas al ejecutable.

---

# Extensibilidad

La arquitectura debe permitir agregar:

* playlists
* múltiples descargas
* historial
* favoritos
* actualizaciones
* configuración avanzada

Sin reescribir los módulos existentes.

---

# Reglas para Claude

Antes de crear un nuevo archivo:

Preguntarse:

¿Ya existe un módulo responsable de esto?

Si la respuesta es sí:

Reutilizar.

---

Antes de crear un nuevo servicio:

Preguntarse:

¿Es una responsabilidad nueva?

Si no lo es:

No crear otro servicio.

---

Antes de agregar una dependencia:

Preguntarse:

¿Realmente aporta valor?

Si no:

No agregarla.

---

# Definición de arquitectura saludable

Una arquitectura se considera saludable cuando:

* ningún módulo hace demasiadas cosas;
* las responsabilidades son claras;
* las dependencias son simples;
* el código se puede leer sin esfuerzo;
* agregar una nueva feature requiere cambios localizados y no una reestructuración completa.

---

# Regla de oro

Si una decisión hace el proyecto más difícil de entender, probablemente es la decisión incorrecta.

La solución más simple que cumpla el objetivo suele ser la mejor.
