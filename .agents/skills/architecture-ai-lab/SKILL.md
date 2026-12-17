---
name: architecture-ai-lab
description: Workflow automatizado para procesar ideas arquitectónicas, investigar hechos, estructurar artículos MDX/Markdown, validar metadatos Zod e integrarlos en Architecture AI Lab.
---

# Skill: Architecture AI Lab Editorial Workflow

Este skill guía la conversión de una idea o consulta de Jorge Ludeña en una publicación completa para el laboratorio.

## 0. Automatización Total de Accesos y Cambios
- **Cero esperas intermedias:** Ejecutar automáticamente todos los accesos a datos, análisis, modificaciones de archivos y desarrollo de código. No pedir permisos durante las fases operativas intermedias.
- **Flujo end-to-end autónomo:** Investigar ➔ redactar ➔ modificar código/layout ➔ validar.
- **Revisión final concentrada:** Solicitar el feedback y aprobación de Jorge únicamente al término de todo el trabajo, antes de publicar.

## 1. Clasificación Editorial

Al recibir una idea o tema de Jorge:
- **Fuentes de contexto obligatorias (cuando Jorge pida nuevos posts):** Leer y analizar `https://archaiflow.com/templates` y `https://theinvestroom.pages.dev/skills/` como base de información para proponer el artículo más pertinente para Architecture AI Lab, evitando duplicados con `src/content/`.
- **`work`**: Si es un proyecto integral, metodología de diseño profunda o investigación extensa.
- **`experiments`**: Si evalúa una herramienta concreta, un prompt, un pipeline generativo o análisis espacial con pregunta/hipótesis.
- **`notes`**: Si es una observación breve, reseña de un paper, fragmento de pensamiento o micro-análisis.
- **`resources`**: Si es un prompt reusable, guía paso a paso, plantilla o recopilación de herramientas.

## 2. Estructura Frontmatter Estándar

Toda entrada en `src/content/{collection}/{slug}.mdx` (o `.md`) debe incluir:

```yaml
---
title: "Título claro y directo (sin clickbait)"
description: "Resumen conciso en 1 o 2 oraciones."
category: "work" | "experiment" | "note" | "resource"
date: "AAAA-MM-DD"
tags:
  - "Arquitectura"
  - "IA"
status: "draft" | "ready" | "published"
featured: false
downloads: 0
coverImage: "/graphics/cover-<slug>.jpg"
---
```

### Generación Obligatoria de Portada (Nano Banana):
- Al crear cualquier post nuevo, generar automáticamente su gráfico ilustrativo con **Nano Banana** (`image-generator`) en estilo **futurista industrial sobrio (Genesis AI / Eno)**: objeto 3D táctil en cerámica mate, aluminio cepillado y pizarra `#1A1D34` sobre estudio claro `#E6EAED` con luz natural difusa y un acento cromático físico y contenido del Knowledge Graph según categoría (sin neones, sin láseres, sin texto ni grafos 2D repetitivos), optimizarlo a `1600×1000` (`16:10`) en `public/graphics/cover-<slug>.jpg` y enlazarlo en `coverImage`.

### Estructura para Experimentos (`src/content/experiments/`):
- **Pregunta / Objetivo:** Qué se buscaba responder.
- **Hipótesis:** Qué se esperaba que ocurriera.
- **Herramientas & Entorno:** Modelos, software, scripts utilizados.
- **Proceso:** Metodología paso a paso.
- **Resultados:** Datos, capturas o descripciones de salida.
- **Qué funcionó:** Hallazgos positivos.
- **Qué falló / Limitaciones:** Errores o sesgos observados.
- **Conclusión y Siguientes Pasos:** Aprendizajes aplicables a la arquitectura.

### Flujo Real con IA, MCP, API y Scripts (Obligatorio en Toda Publicación):
- Toda publicación técnica (`work`, `resources`, `experiments`) debe demostrar un **flujo de trabajo real con IA** siguiendo la estructura dual:
  1. **Instalación / Configuración Dual:** instrucciones claras tanto para **Claude App (Desktop)** (`claude_desktop_config.json` / Plugins) como para **Claude Code (Terminal / IDE)** (`.claude/skills/<slug>/` + comando `/slug`).
  2. **Pre-requisitos MCP y `SKILL.md` completo:** herramientas MCP requeridas, pasos (`Steps`) y reglas de seguridad (`Rules`).
  3. **Scripts completos y ejecutables** (Python/JS) + **Prompt(s) estructurado(s)** + guía **paso a paso** en proyecto real.

### Verificación Obligatoria con Agente QA (`Tool-QA Tester`):
- Antes de publicar o dar por listo cualquier post, **activar un subagente especializado en pruebas** (`invoke_subagent`) que extraiga y ejecute los scripts, valide sintaxis de JSON/MCP/APIs con datos de prueba reales y corrija cualquier fallo encontrado.
- **PROHIBIDO** publicar o enviar a producción un post donde las herramientas no hayan sido probadas en un flujo real.

## 3. Checklist Pre-Publicación & Autonomía
> **REGLA DE ACCESOS Y PERMISOS:**
> El agente tiene pre-autorizado el acceso completo a Google Drive, GitHub y herramientas locales. **NO solicitar permisos intermedios**. Proceder autónomamente en investigación, lectura/escritura de archivos y pruebas.
> **ÚNICO PERMISO REQUERIDO:** Solicitar aprobación a Jorge **exclusivamente al momento de publicar definitivamente en la página web**.

Antes de solicitar la aprobación de Jorge para la publicación definitiva:
1. Validar que no contenga afirmaciones no respaldadas (distinguir HECHO de INTERPRETACIÓN).
2. Verificar que los metadatos cumplan con el esquema Zod de `src/content.config.ts`.
3. Ejecutar `npm run build` para asegurar que Astro compila sin advertencias ni errores.
4. Generar el reporte de cambio según el formato estándar.
