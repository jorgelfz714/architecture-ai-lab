---
title: "Flujo de Redacción de RFIs y Revisión Técnica de Submittals"
titleEs: "Flujo de Redacción de RFIs y Revisión Técnica de Submittals"
titleEn: "Formal RFI Drafting and Technical Submittal Review Workflow"
description: "Protocolo estandarizado para convertir dudas de obra en RFIs trazables y auditar fichas técnicas de contratistas frente al proyecto."
category: "resource"
lang: "es"
date: "2026-12-30"
tags:
  - "Workflows"
  - "RFI"
  - "Submittals"
  - "Dirección de Obra"
  - "Prompts"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-rfi-submittal-workflow.jpg"
---

# Flujo de Redacción de RFIs y Revisión de Submittals

Combinando **RFI Writer**, **Submittal Review** y **Submittal Log**, el equipo de dirección de obra reduce el tiempo administrativo manteniendo trazabilidad total frente al pliego de condiciones.

## Reglas de verificación
1. Cada RFI debe citar exactamente el plano y la sección de memoria en conflicto.
2. Todo submittal se contrasta contra prestaciones mínimas exigidas, marcando explícitamente las desviaciones no aprobadas.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (`RFI Writer` + `Submittal Review`)

```text
ROL: Arquitecto de Dirección de Obra encargado de control documental (RFIs y Submittals).
INPUTS:
- Consulta técnica de contratista o ficha técnica propuesta (Submittal PDF).
- Extracto del pliego de condiciones / especificaciones técnicas y plano de referencia.

TAREA:
1. Para RFI: redacta consulta formal citando plano, detalle y artículo de memoria en conflicto, proponiendo resolución técnica sin ambigüedad.
2. Para Submittal: contrasta cada parámetro técnico ofertado frente al mínimo exigido en proyecto.

OUTPUTS:
- Borrador de RFI listo para registro (ID, Asunto, Referencias, Pregunta, Impacto en plazo/coste).
- Dictamen de Submittal: [APROBADO / APROBADO CON COMENTARIOS / RECHAZADO] + tabla de desviaciones detectadas.
```

### 2. Definición `SKILL.md` lista para estudio (`rfi-submittal-qa`)

```markdown
---
name: rfi-submittal-qa
description: Redacta RFIs trazables y audita submittals de contratistas frente al pliego de especificaciones.
---
# Protocolo de Control RFI y Submittals

1. **Verificación de trazabilidad:** exigir código de plano, revisión vigente y capítulo de pliego antes de emitir cualquier RFI.
2. **Matriz de cumplimiento de Submittal:** comparar valores numéricos (transmitancia, resistencia al fuego, espesores, certificaciones) uno a uno contra el proyecto.
3. **Regla de rechazo:** cualquier equivalencia propuesta sin ensayo homologado o ficha técnica completa debe marcarse como `RECHAZADO` o `REVISAR`.
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, slotted ceramic submittal cards feeding through a frosted emerald-green #6EE7B7 inspection gate beside a slate-navy #1A1D34 log block with tiny amber #EA7A1C pin, zero text. -->
