# TESTING.md

# Estrategia de pruebas

Este documento define qué debe probarse, cuándo probarlo y qué condiciones se consideran aceptables para dar por terminado un cambio.

---

## Objetivo

Asegurar que el proyecto:
- funcione de extremo a extremo,
- no rompa el flujo principal,
- mantenga estabilidad al crecer,
- pueda empaquetarse sin sorpresas.

---

## Principio general

Toda feature importante debe validarse antes de considerarse lista.

No basta con que “compile”.
Debe funcionar como producto.

---

## Tipos de pruebas

### 1. Unitarias
Prueban funciones o clases aisladas.

Ejemplos:
- validación de URLs,
- sanitización de nombres,
- construcción de rutas,
- parsing de metadatos,
- transformación de formatos.

### 2. Integración
Prueban cómo interactúan módulos entre sí.

Ejemplos:
- API + service,
- service + filesystem,
- descarga + conversión,
- frontend + backend.

### 3. Smoke tests
Verifican que la app arranca y responde.

Ejemplos:
- el servidor inicia,
- la página carga,
- el endpoint principal responde,
- el frontend muestra el estado correcto.

### 4. End-to-end manual
Prueban el flujo real de uso.

Ejemplo:
- pegar URL,
- analizar,
- elegir formato,
- descargar,
- verificar archivo final.

---

## Qué debe probarse siempre

### Flujo principal
- pegar una URL,
- validar,
- obtener metadata,
- seleccionar MP3 o MP4,
- descargar,
- verificar archivo generado.

### Manejo de errores
- URL inválida,
- video no disponible,
- formato inexistente,
- ausencia de `ffmpeg`,
- problemas de permisos,
- fallos de red,
- ruta de salida inválida.

### UX
- estados de loading,
- mensajes de éxito,
- mensajes de error,
- botón deshabilitado cuando corresponde,
- progreso visible.

### Empaquetado
- ejecución normal con Python,
- ejecución empaquetada,
- apertura automática del navegador,
- cierre limpio de la app.

---

## Casos mínimos obligatorios

### Validación de URL
Debe rechazar:
- cadenas vacías,
- texto no válido,
- URLs no compatibles.

Debe aceptar:
- URLs válidas de YouTube.

---

### Metadata
Debe verificar:
- título,
- duración,
- miniatura si está disponible,
- formatos disponibles.

---

### Descarga MP4
Debe comprobar:
- selección de calidad,
- descarga completa,
- archivo final creado,
- nombre correcto del archivo.

---

### Descarga MP3
Debe comprobar:
- extracción de audio,
- conversión correcta,
- archivo final en formato esperado,
- calidad configurada.

---

### Errores esperados
Cada error importante debe tener:
- un mensaje entendible,
- una causa clara,
- una salida segura.

---

## Criterio de aceptación

Un cambio se considera aprobado si:
- el flujo principal sigue funcionando,
- el nuevo comportamiento responde como se espera,
- no rompe pruebas existentes,
- el proyecto continúa ejecutándose sin errores visibles.

---

## Regla de regresión

Si un cambio arregla algo pero rompe otra parte del flujo, no se considera terminado.

Antes de cerrar una tarea, confirmar que:
- no se rompió la UI,
- no se rompió la API,
- no se rompió la descarga,
- no se rompió la conversión,
- no se rompió el empaquetado.

---

## Orden recomendado de pruebas

1. Validaciones.
2. Servicios.
3. API.
4. UI básica.
5. Flujo completo.
6. Empaquetado.

---

## Pruebas manuales mínimas para cada entrega

- Abrir la app.
- Pegar una URL válida.
- Analizar el contenido.
- Descargar MP3.
- Descargar MP4.
- Verificar archivo final.
- Forzar un error controlado.
- Confirmar que el mensaje es claro.

---

## Datos de prueba

Usar casos reproducibles y estables.

Evitar depender de ejemplos frágiles o cambios aleatorios.

Si un video de prueba deja de existir, reemplazarlo por otro caso estable y documentarlo.

---

## Qué NO reemplaza a las pruebas

- una inspección visual rápida,
- una compilación exitosa,
- una ejecución parcial.

Eso ayuda, pero no alcanza.

---

## Regla de terminación

Una tarea no está terminada hasta que:
- fue implementada,
- fue verificada,
- y no introdujo regresiones obvias.

---

## Regla final

Lo que no se prueba, no se considera confiable.