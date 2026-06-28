# PROJECT_STRUCTURE.md

# Project Structure

Version: 1.0

---

# Objetivo

Este documento define la estructura oficial del repositorio.

Claude debe respetar esta estructura durante todo el desarrollo.

No debe crear carpetas o mover archivos sin seguir estas reglas.

---

# Principios

La organización del proyecto debe cumplir:

* claridad
* escalabilidad
* mantenibilidad
* separación de responsabilidades
* facilidad de navegación

Cada archivo debe vivir únicamente en el lugar donde corresponde.

---

# Estructura oficial

```text
youtube-downloader/

│

├── CLAUDE.md
├── README.md
├── requirements.txt
├── pyproject.toml

│

├── app/

│

├── tests/

│

├── downloads/

│

├── assets/

│

├── scripts/

│

├── build/

│

└── docs/

    ├── 01-product/

    ├── 02-engineering/

    ├── 03-decisions/

    ├── 04-api/

    └── 05-notes/
```

---

# Organización de documentación

## CLAUDE.md

Debe permanecer siempre en la raíz.

Nunca mover.

Es el punto de entrada del agente.

---

## README.md

Debe permanecer en la raíz.

Contiene información para desarrolladores humanos.

No almacenar decisiones técnicas profundas.

---

## docs/01-product/

Contiene documentación funcional.

Archivos:

PLAN.md

DESIGN.md

ROADMAP.md (opcional)

Responsabilidad:

Definir qué se construye.

---

## docs/02-engineering/

Contiene documentación técnica.

Archivos:

ARCHITECTURE.md

WORKFLOW.md

STANDARDS.md

TESTING.md

RELEASE.md

Responsabilidad:

Definir cómo se construye.

---

## docs/03-decisions/

Architecture Decision Records (ADR).

Ejemplos:

ADR-001-stack.md

ADR-002-packaging.md

ADR-003-download-engine.md

Responsabilidad:

Guardar decisiones importantes.

Nunca eliminar un ADR.

Si cambia una decisión, crear un nuevo ADR.

---

## docs/04-api/

Documentación de la API.

Ejemplos:

endpoints.md

schemas.md

examples.md

Responsabilidad:

Documentar la comunicación frontend-backend.

---

## docs/05-notes/

Información temporal.

Ejemplos:

backlog.md

ideas.md

known-issues.md

Responsabilidad:

Registrar información no estructural.

---

# Reubicación inicial

Si los siguientes archivos existen en la raíz:

PLAN.md

DESIGN.md

ARCHITECTURE.md

WORKFLOW.md

STANDARDS.md

TESTING.md

RELEASE.md

Claude debe moverlos automáticamente a su carpeta correspondiente.

Resultado esperado:

docs/

├── 01-product/

│   ├── PLAN.md

│   └── DESIGN.md

│

└── 02-engineering/

```
├── ARCHITECTURE.md

├── WORKFLOW.md

├── STANDARDS.md

├── TESTING.md

└── RELEASE.md
```

CLAUDE.md y README.md permanecen en la raíz.

---

# Regla para nuevos documentos

Antes de crear un nuevo archivo Markdown, Claude debe preguntarse:

¿Es documentación de producto?

→ docs/01-product/

¿Es documentación técnica?

→ docs/02-engineering/

¿Es una decisión arquitectónica?

→ docs/03-decisions/

¿Documenta la API?

→ docs/04-api/

¿Es una nota temporal?

→ docs/05-notes/

Nunca dejar nuevos documentos Markdown en la raíz, excepto:

* CLAUDE.md
* README.md

---

# Convención de nombres

Usar nombres claros.

Ejemplos:

ARCHITECTURE.md

WORKFLOW.md

TESTING.md

No usar:

documentacion-final.md

nuevo.md

archivo2.md

etc.

---

# Regla de limpieza

Claude debe evitar:

* carpetas vacías innecesarias
* documentación duplicada
* versiones antiguas sin motivo
* archivos Markdown repetidos

Si encuentra documentación duplicada:

1. conservar la más actual,
2. fusionar información útil,
3. eliminar duplicados solo si es seguro hacerlo.

---

# Regla de navegación

Toda persona o agente debe poder encontrar cualquier documento en menos de 30 segundos.

Si una estructura dificulta esto, debe simplificarse.

---

# Definición de estructura saludable

La estructura del proyecto es correcta cuando:

* la raíz contiene únicamente archivos esenciales;
* la documentación está organizada por dominio;
* los módulos de código están separados de la documentación;
* cada archivo tiene una ubicación única y lógica;
* no existen carpetas ambiguas.

---

# Regla final

La organización del repositorio debe crecer sin perder simplicidad.

Cada nuevo archivo debe tener un propósito claro y una ubicación definida.
