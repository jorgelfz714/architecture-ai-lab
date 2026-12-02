---
title: "Checklist Automatizado de Salud del Modelo BIM en Revit"
titleEs: "Checklist Automatizado de Salud del Modelo BIM en Revit"
titleEn: "Automated BIM Model Health Audit Checklist in Revit"
description: "Workflow operativo para auditar modelos Revit frente a familias pesadas, advertencias acumuladas, vínculos CAD residuales y errores de nomenclatura."
category: "resource"
lang: "es"
date: "2026-12-09"
tags:
  - "Workflows"
  - "BIM"
  - "Revit"
  - "QA"
  - "Model Health"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-bim-health-workflow.jpg"
---

# Checklist Automatizado de Salud del Modelo BIM en Revit

Un modelo BIM lento o corrupto no falla por falta de hardware: falla por acumulación silenciosa de malas prácticas. Este protocolo combina el perfil de **BIM Architect** con **Model Health Audit** para ejecutar una auditoría preventiva semanal.

## Indicadores críticos a auditar
- **Advertencias activas (`Warnings`):** clasificación por severidad (muros superpuestos, habitaciones no cerradas, uniones inválidas).
- **Vínculos e importaciones CAD residuales:** localización exacta de `.dwg` importados en lugar de vinculados.
- **Familias sobredimensionadas y grupos anidados:** detección de geometría importada sin parametrizar que degrada el tiempo de apertura.
- **Integridad de vistas y nomenclatura:** verificación de plantillas asignadas y nombres conformes al BEP del estudio.

## Prompt de auditoría rápida vía MCP

```text
Ejecuta una auditoría de salud sobre el modelo BIM conectado. Agrupa las incidencias en cuatro bloques:
1. Warnings críticos que afectan geometría o cómputos.
2. Importaciones CAD sueltas (indicando vista y Element ID).
3. Familias con peso o anidamiento anómalo.
4. Vistas sin plantilla asignada o fuera de nomenclatura estándar.
Ordena el resultado por impacto en estabilidad del archivo.
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, stepped slate-navy #1A1D34 and matte off-white ceramic modular BIM blocks inspected by a frosted pale emerald-green #6EE7B7 scanning plate and a tiny matte amber #EA7A1C calibration pin, zero text. -->
