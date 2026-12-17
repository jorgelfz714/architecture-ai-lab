---
title: "Coordinación Previa Arquitectura–MEP y Auditoría Cruzada de Pliegos"
titleEs: "Coordinación Previa Arquitectura–MEP y Auditoría Cruzada de Pliegos"
titleEn: "Early Architecture–MEP Coordination and Cross-Spec Audit Workflow"
description: "Flujo operativo con **Senior MEP Engineer** y **Spec Review** para detectar incompatibilidades entre planos arquitectónicos, cuartos técnicos y especificaciones."
category: "resource"
lang: "es"
date: "2027-01-27"
tags:
  - "Workflows"
  - "MEP"
  - "Especificaciones"
  - "Coordinación"
  - "BIM"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-mep-spec-workflow.jpg"
---

# Coordinación Previa Arquitectura–MEP y Auditoría de Pliegos

Antes de emitir el proyecto de ejecución, este workflow cruza las reservas espaciales de climatización, electricidad y fontanería contra las secciones arquitectónicas y el pliego de condiciones.

## Puntos críticos revisados
- Coherencia entre potencia de equipos especificados y dimensiones reales de cuartos técnicos.
- Eliminación de contradicciones entre marcas o sistemas descritos en memoria y familias modeladas en plano.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Coordinador técnico Arquitectura–MEP y auditor de pliegos de condiciones (Senior MEP Engineer + Spec Review).
TAREA: Detectar inconsistencias espaciales y documentales antes de emitir el Proyecto de Ejecución.

INPUTS:
- Tabla de cuartos técnicos en arquitectura (nombre, m² útiles, ancho puerta, altura libre): [Pegar tabla]
- Listado de equipos principales MEP (climatizadoras, cuadros, grupos, dimensiones + zona mantenimiento): [Pegar datos]
- Extracto del pliego de condiciones / memoria constructiva: [Pegar capítulos clave]

OUTPUTS OBLIGATORIOS:
1. Matriz de colisiones espaciales (`Equipo | Cuarto asignado | Espacio requerido con mantenimiento | Estado OK/FAIL`).
2. Lista de contradicciones entre pliego escrito, mediciones y planos de arquitectura.
```

### 2. Configuración MCP para auditoría cruzada BIM–Pliego (`mcp_mep_spec_audit.json`)

```json
{
  "mcpServers": {
    "bim-schedules": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "./exports_bim_csv"
      ]
    },
    "project-specs": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "./pliegos_condiciones"
      ]
    }
  }
}
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, dual-layer architectural ceramic frame and brushed aluminum MEP conduit network passing through a frosted emerald-green #6EE7B7 clash-check gate with tiny amber #EA7A1C pin, zero text. -->
