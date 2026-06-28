
## `PLAN.md`

```md
# PLAN.md

## Objetivo
Llevar el proyecto desde cero hasta un MVP funcional de YouTube Downloader web local, con descarga de MP3 y MP4, listo para empaquetar como `.exe`.

## Fase 0 — Definición mínima del producto
### Meta
Aclarar exactamente qué hace el MVP y qué no hace.

### Tareas
1. Definir flujo principal.
2. Definir formatos soportados:
   - MP4 video.
   - MP3 audio.
3. Definir carpeta de salida.
4. Definir mensajes de error básicos.
5. Definir criterios de terminado del MVP.

### Resultado esperado
Un alcance cerrado y simple.

---

## Fase 1 — Bootstrap del proyecto
### Meta
Crear la base técnica del repositorio.

### Tareas
1. Crear estructura de carpetas.
2. Crear entorno virtual.
3. Definir dependencias.
4. Preparar archivo de arranque.
5. Configurar el servidor local.
6. Crear la ruta principal y la página inicial.

### Resultado esperado
La web abre en localhost y muestra una pantalla base.

---

## Fase 2 — Núcleo de descarga
### Meta
Construir el servicio que resuelve URLs y descarga contenido.

### Tareas
1. Integrar `yt-dlp`.
2. Validar URLs.
3. Obtener metadata del video.
4. Detectar formatos disponibles.
5. Descargar video en MP4.
6. Descargar audio en MP3.
7. Manejar errores de red, formato y disponibilidad.
8. Agregar salida controlada para guardar archivos.

### Resultado esperado
Ya se puede descargar contenido con el backend.

---

## Fase 3 — Conversión y variantes
### Meta
Agregar soporte real para variantes de salida.

### Tareas
1. Integrar `ffmpeg` para conversiones.
2. Exponer opciones de calidad para MP4.
3. Exponer opciones de audio para MP3.
4. Definir naming de archivos.
5. Verificar compatibilidad con rutas locales.
6. Manejar ausencia de `ffmpeg`.

### Resultado esperado
El usuario elige formato y obtiene el archivo correcto.

---

## Fase 4 — Frontend funcional
### Meta
Construir una interfaz simple y clara.

### Tareas
1. Formulario para pegar URL.
2. Botón para analizar.
3. Mostrar título, duración y formatos.
4. Selector de tipo de descarga.
5. Selector de calidad.
6. Estado de progreso.
7. Mensajes de éxito y error.
8. Link o ubicación del archivo descargado.

### Resultado esperado
La app se siente como una webapp completa, aunque simple.

---

## Fase 5 — Integración completa
### Meta
Unir frontend y backend sin fricción.

### Tareas
1. Conectar el formulario con el endpoint.
2. Devolver metadata desde el backend.
3. Lanzar descargas desde la UI.
4. Mostrar errores amigables.
5. Confirmar persistencia de archivos.
6. Probar el flujo completo de punta a punta.

### Resultado esperado
El usuario puede usar la app sin tocar terminal.

---

## Fase 6 — Pulido del MVP
### Meta
Dejar el producto estable y presentable.

### Tareas
1. Mejorar textos y feedback visual.
2. Limpiar logs.
3. Revisar estructura del código.
4. Reducir duplicación.
5. Agregar validaciones finales.
6. Documentar instalación y uso.

### Resultado esperado
Un MVP prolijo y entendible.

---

## Fase 7 — Empaquetado como `.exe`
### Meta
Convertir la app en un ejecutable de escritorio.

### Tareas
1. Configurar PyInstaller.
2. Incluir arranque del servidor local.
3. Abrir el navegador automáticamente.
4. Verificar cierre correcto.
5. Resolver rutas de assets.
6. Documentar dependencia de `ffmpeg`.
7. Generar build de prueba.
8. Corregir errores de empaquetado.

### Resultado esperado
Un `.exe` que abre la webapp local sin que el usuario haga nada más.

---

## Fase 8 — Verificación final
### Meta
Validar que todo funciona como producto.

### Checklist
- La app abre en localhost.
- La URL se valida correctamente.
- La metadata se obtiene bien.
- MP3 descarga y convierte bien.
- MP4 descarga bien.
- Los errores se muestran claramente.
- El `.exe` abre la app.
- El cierre es limpio.
- La experiencia es usable para un usuario no técnico.

### Resultado esperado
Producto listo para uso local.

---

## Orden recomendado de ejecución
1. Bootstrap.
2. Núcleo de descarga.
3. Conversión.
4. Frontend.
5. Integración.
6. Pulido.
7. Empaquetado.
8. Verificación final.

## Regla de avance
No pasar de fase hasta que la fase actual funcione de forma estable.