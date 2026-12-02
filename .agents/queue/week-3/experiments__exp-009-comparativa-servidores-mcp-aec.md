---
title: "EXP_009: Comparativa de Fiabilidad entre Servidores MCP para Software AEC"
titleEs: "EXP_009: Comparativa de Fiabilidad entre Servidores MCP para Software AEC"
titleEn: "EXP_009: Reliability Benchmark Across AEC MCP Servers (Revit, Rhino, FreeCAD)"
description: "Evaluación comparativa de latencia, manejo de errores transaccionales y control geométrico entre los principales servidores MCP de arquitectura."
category: "experiment"
lang: "es"
date: "2026-12-23"
tags:
  - "Experiments"
  - "MCP"
  - "Revit"
  - "Rhino"
  - "FreeCAD"
status: "published"
featured: false
question: "Evaluación práctica de EXP_009: Comparativa de Fiabilidad entre Servidores MCP para Software AEC."
idCode: "EXP_009"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-mcp-benchmark-exp.jpg"
---

# EXP_009: Comparativa de Fiabilidad entre Servidores MCP AEC

## Objetivo
Evaluar en condiciones reales la estabilidad de **Revit MCP (pyRevit)**, **Rhino MCP** y **FreeCAD MCP** ante operaciones encadenadas de lectura y escritura geométrica.

## Conclusiones empíricas
- **Lectura y auditoría (QA):** fiabilidad muy alta en los tres entornos; ideal para inventarios, búsqueda de incidencias y extracción de parámetros.
- **Escritura paramétrica:** requiere transacciones atómicas cortas y verificación posterior obligatoria tras cualquier excepción de API.

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, three parallel precision gauge lanes in ceramic and slate-navy #1A1D34 with pale mint #6EE7B7 status bars and coral-crimson #E04F5F error threshold marker, zero text. -->
