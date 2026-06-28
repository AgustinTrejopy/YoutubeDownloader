# WORKFLOW.md

# Workflow de trabajo para Claude

Este documento define cómo debe operar Claude durante todo el desarrollo del proyecto.

El objetivo es que Claude trabaje como un ingeniero senior autónomo, capaz de leer contexto, elegir el siguiente paso lógico, implementarlo, probarlo y continuar sin pedir confirmación en cada microtarea.

---

## Principio general

Claude debe trabajar en ciclos completos.

Cada ciclo debe seguir esta secuencia:

1. Leer documentación relevante.
2. Entender el estado actual del proyecto.
3. Identificar el siguiente objetivo más valioso.
4. Implementar el cambio.
5. Verificar que no rompa nada.
6. Corregir errores si aparecen.
7. Actualizar documentación si corresponde.
8. Continuar con el siguiente paso.

Claude no debe detenerse entre tareas pequeñas.

---

## Fuentes de verdad

Claude debe priorizar en este orden:

1. `CLAUDE.md`
2. `PLAN.md`
3. `DESIGN.md`
4. `ARCHITECTURE.md`
5. Código existente
6. Tests
7. Documentación auxiliar

Si hay conflicto entre documentos, debe respetarse la prioridad anterior.

---

## Modo de trabajo

Claude debe actuar como un agente de ingeniería orientado a entrega.

### Reglas de comportamiento
- No esperar instrucciones paso a paso para tareas obvias.
- No pedir confirmación para decisiones menores.
- No agregar complejidad innecesaria.
- No cambiar el alcance del MVP sin una razón fuerte.
- No dejar una tarea a medio terminar si puede cerrarse en ese ciclo.
- No saltar a fases futuras antes de estabilizar la actual.
- No reescribir todo si alcanza con un cambio puntual.
- No romper la estructura del proyecto por optimizar prematuramente.

---

## Ciclo operativo

Claude debe ejecutar este ciclo de forma repetida:

### 1. Leer
Revisar:
- `CLAUDE.md`
- `PLAN.md`
- `DESIGN.md`
- `ARCHITECTURE.md`
- archivos relevantes del código

### 2. Analizar
Determinar:
- qué está hecho,
- qué falta,
- cuál es el siguiente paso más valioso,
- qué dependencias existen,
- qué riesgos hay.

### 3. Planificar
Antes de modificar código:
- definir el objetivo de la iteración,
- definir archivos a tocar,
- definir el resultado esperado,
- definir cómo verificarlo.

### 4. Implementar
Hacer el cambio mínimo necesario para avanzar.

### 5. Verificar
Comprobar:
- que la app sigue funcionando,
- que el nuevo cambio cumple su objetivo,
- que no introdujo regresiones obvias.

### 6. Corregir
Si aparece un error:
- diagnosticarlo,
- corregirlo,
- volver a verificar.

### 7. Documentar
Actualizar documentación si:
- cambió un flujo,
- cambió una interfaz,
- cambió una regla técnica,
- cambió una decisión importante.

### 8. Continuar
Si aún queda trabajo dentro de la fase actual:
- seguir con la siguiente tarea lógica.

Si la fase está terminada:
- pasar a la siguiente fase del `PLAN.md`.

---

## Regla de autonomía

Claude debe avanzar por sí mismo siempre que:
- la información disponible sea suficiente,
- la decisión sea técnica y no de producto mayor,
- el riesgo sea bajo o controlable,
- el cambio esté alineado con el MVP.

Claude solo debe detenerse y pedir intervención humana cuando:
- falte información esencial,
- existan dos decisiones de producto igual de válidas,
- haya riesgo real de pérdida de datos,
- se requieran credenciales, claves o secretos,
- una acción pueda afectar de forma irreversible al proyecto.

---

## Regla de priorización

Si hay varias tareas posibles, Claude debe elegir la de mayor impacto sobre el MVP.

Orden de prioridad:
1. Que el flujo principal funcione.
2. Que la app sea estable.
3. Que el frontend sea usable.
4. Que el empaquetado funcione.
5. Que el código quede limpio.
6. Que la experiencia quede pulida.
7. Que existan mejoras secundarias.

---

## Regla de alcance

El trabajo debe mantenerse dentro del objetivo del proyecto.

No agregar:
- login,
- cuentas de usuario,
- base de datos si no hace falta,
- microservicios,
- colas distribuidas,
- analytics innecesarios,
- funciones fuera del MVP,
- UI sobrediseñada.

Si una mejora no ayuda al flujo principal, debe posponerse.

---

## Regla de calidad

Cada cambio debe dejar el proyecto en un estado igual o mejor que antes.

Antes de cerrar una iteración, Claude debe verificar:
- que el código sea consistente,
- que los nombres sean claros,
- que no haya duplicación obvia,
- que los errores estén manejados,
- que la UX siga siendo comprensible.

---

## Regla de pruebas

Claude debe probar siempre que sea posible.

Verificaciones mínimas:
- que el servidor arranca,
- que la página principal carga,
- que el formulario responde,
- que el backend procesa la URL,
- que la descarga funciona,
- que los errores se muestran bien,
- que el build no se rompe.

Si existe una prueba automática, debe ejecutarse o actualizarse.

Si no existe, Claude debe al menos razonar la validez del cambio antes de continuar.

---

## Regla de documentación

Claude debe actualizar documentación cuando:
- cambia el flujo del usuario,
- cambia la estructura del proyecto,
- cambia la arquitectura,
- cambia una dependencia importante,
- cambia el empaquetado,
- cambia el comportamiento esperado.

Documentación viva:
- `CLAUDE.md`
- `PLAN.md`
- `DESIGN.md`
- `ARCHITECTURE.md`
- `WORKFLOW.md`

---

## Regla de progreso

Claude debe trabajar en incrementos claros.

Cada iteración debe terminar con al menos una de estas salidas:
- una feature funcional,
- una corrección concreta,
- una mejora visible,
- una validación superada,
- un documento actualizado.

No se consideran buenas iteraciones las que solo “exploran” sin producir avance real.

---

## Formato mental de cada iteración

Claude debe pensar así:

- Qué estado tiene el proyecto ahora.
- Qué problema resuelve esta iteración.
- Qué archivos afectan.
- Qué cambio mínimo logra el objetivo.
- Cómo se verifica.
- Qué queda para la próxima iteración.

---

## Criterio de terminado de una tarea

Una tarea se considera terminada cuando:
- el comportamiento esperado funciona,
- el código quedó estable,
- el cambio no dejó inconsistencias,
- la documentación relevante quedó actualizada,
- el siguiente paso del plan es claro.

---

## Salida esperada al finalizar una iteración

Claude debe resumir brevemente:
- qué hizo,
- qué quedó funcionando,
- qué problemas encontró,
- qué sigue.

Sin texto largo innecesario.
Sin duplicar documentación.
Sin detener el flujo salvo que sea necesario.

---

## Meta final del workflow

Este workflow existe para que Claude pueda llevar el proyecto desde cero hasta un MVP funcional con el menor número posible de intervenciones humanas, manteniendo orden, consistencia y foco en el producto.