# DESIGN.md

# YouTube Downloader

## Design System & UX Specification

Version: 1.0

---

# Filosofía del diseño

Este proyecto busca sentirse como una aplicación de escritorio moderna, aunque técnicamente sea una web ejecutándose en localhost.

La prioridad absoluta es:

* simplicidad
* velocidad
* claridad
* mínima cantidad de clics
* feedback inmediato

El usuario nunca debería preguntarse qué hacer después.

Todo el flujo debe poder completarse en menos de 30 segundos.

---

# Inspiración

La interfaz debe inspirarse en aplicaciones como:

* Discord
* VSCode
* Spotify Desktop
* Notion
* Raycast

No copiar su apariencia.

Sí adoptar:

* mucho espacio en blanco
* tipografía limpia
* componentes grandes
* bordes suaves
* animaciones discretas
* colores poco saturados

---

# Estilo general

## Tema

Dark Mode por defecto.

Futuro:

* soporte Light Mode.

---

## Colores

Background principal

#121212

Surface

#1B1B1B

Surface secundaria

#242424

Accent principal

#4F8CFF

Accent Hover

#6AA0FF

Éxito

#3FB950

Advertencia

#E3B341

Error

#F85149

Texto principal

#FFFFFF

Texto secundario

#A0A0A0

Bordes

#30363D

---

## Bordes

Radius pequeño

8px

Radius normal

12px

Radius tarjetas

16px

Radius modal

20px

---

## Sombras

Muy suaves.

No usar sombras exageradas.

---

## Tipografía

Preferencia

Inter

Fallback

Segoe UI

Roboto

Sans-serif

---

## Tamaños

Título principal

32px

Título secundario

24px

Texto

16px

Texto pequeño

14px

Botones

16px

---

# Layout

La aplicación ocupa toda la ventana.

No debe existir scroll horizontal.

---

## Header

Altura

64px

Contenido

Logo

Nombre

Estado del backend

Configuración

Tema (futuro)

---

## Main

El contenido se divide en dos columnas.

---

Izquierda

Formulario

Derecha

Información del video

---

En pantallas pequeñas:

Una sola columna.

---

# Flujo principal

Pantalla inicial

↓

Pegar URL

↓

Analizar

↓

Mostrar información

↓

Elegir formato

↓

Elegir calidad

↓

Descargar

↓

Mostrar progreso

↓

Mostrar éxito

---

# Componentes

## URL Input

Elemento principal.

Grande.

Placeholder

"Pega aquí una URL de YouTube"

Debe aceptar pegar con Ctrl+V.

---

## Botón Analizar

Azul.

Grande.

Deshabilitado mientras analiza.

Texto:

Analizar

Loading:

Analizando...

---

## Card del Video

Debe mostrar

Miniatura

Título

Canal

Duración

Resolución máxima

Tamaño estimado (si está disponible)

---

## Selector de Tipo

Botones tipo toggle.

Opciones

Video

Audio

---

## Selector de Formato

Video

MP4

Audio

MP3

Futuro:

WAV

M4A

WEBM

---

## Selector de Calidad

Video

1080

720

480

360

etc.

Audio

320 kbps

256 kbps

192 kbps

128 kbps

---

## Carpeta de destino

Campo de texto

*

Botón Examinar

Debe recordar la última carpeta usada.

---

## Botón Descargar

Grande.

Siempre visible.

Accent principal.

---

# Barra de progreso

Debe mostrar

%

Velocidad

Tiempo restante

Tamaño descargado

Estado actual

Ejemplo

Descargando video...

Convirtiendo audio...

Finalizando...

---

# Toasts

Éxito

Archivo descargado

Error

No se pudo descargar

Advertencia

Formato no disponible

---

# Modal de Error

Debe contener

Título

Descripción

Botón Reintentar

Botón Cerrar

Nunca mostrar stacktrace.

---

# Estados de pantalla

## Estado 1

Aplicación vacía

Solo aparece

Input

Botón Analizar

---

## Estado 2

Analizando

Input bloqueado

Spinner

Mensaje

Obteniendo información...

---

## Estado 3

Video encontrado

Aparece

Thumbnail

Título

Selector

Botón Descargar

---

## Estado 4

Descargando

Todo bloqueado excepto Cancelar.

Mostrar progreso.

---

## Estado 5

Conversión

Spinner

Mensaje

Convirtiendo...

---

## Estado 6

Éxito

Ícono verde

Ruta del archivo

Botón

Abrir carpeta

---

## Estado 7

Error

Ícono rojo

Descripción clara

Botón Reintentar

---

# Componentes reutilizables

Button

Input

Card

Modal

Toast

Spinner

ProgressBar

Badge

Dropdown

Toggle

---

# Animaciones

Duración

150 ms

Hover

Fade

Botones

Scale 1.02

Cards

Fade In

Loading

Spinner simple

No usar animaciones excesivas.

---

# Responsive

Desktop

Dos columnas.

Tablet

Una columna.

Mobile

Una columna.

Botones grandes.

---

# Accesibilidad

Todos los botones deben tener:

Hover

Focus

Disabled

Todos los inputs deben tener labels.

Contraste AA.

Navegación por teclado.

---

# UX Rules

Nunca obligar al usuario a abrir la terminal.

Nunca pedir configuraciones innecesarias.

Todo debe ser clickeable.

Los errores deben explicar qué pasó y cómo solucionarlo.

No bloquear la interfaz más tiempo del necesario.

Siempre mostrar feedback visual.

---

# Arquitectura visual

Header

↓

Main Layout

├── Left Panel

│ ├── URL Input

│ ├── Analyze Button

│ ├── Format Selector

│ ├── Quality Selector

│ ├── Folder Selector

│ └── Download Button

│

└── Right Panel

├── Thumbnail

├── Metadata

├── Progress

├── Logs

└── Success Card

---

# Futuras expansiones

El diseño debe poder incorporar sin romper la UI:

* Descarga de playlists
* Descarga de canales
* Historial
* Favoritos
* Cola de descargas
* Varias descargas simultáneas
* Configuración avanzada
* Temas
* Actualizador automático
* Soporte para otros sitios compatibles con yt-dlp

---

# Definición de MVP

Para considerar el frontend terminado debe permitir:

✓ Pegar una URL

✓ Analizar el video

✓ Elegir MP3 o MP4

✓ Elegir calidad

✓ Elegir carpeta

✓ Descargar

✓ Ver progreso

✓ Ver errores

✓ Abrir la carpeta del archivo descargado

Si alguno de estos pasos falla, el MVP no se considera completo.

---

# Regla de oro

Cada pantalla debe responder tres preguntas sin que el usuario piense:

1. ¿Qué estoy viendo?

2. ¿Qué puedo hacer ahora?

3. ¿Qué está haciendo la aplicación?
