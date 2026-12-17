---
title: "EXP_012: Agentes Especializados en Equipamientos Universitarios y Cívicos"
titleEs: "EXP_012: Agentes Especializados en Equipamientos Universitarios y Cívicos"
titleEn: "EXP_012: Evaluating Specialized Agents on Campus and Civic Buildings"
description: "Benchmark sobre la capacidad de agentes sectoriales (**Higher Education** + **Civic Architect**) para auditar edificios públicos complejos."
category: "experiment"
lang: "es"
date: "2027-01-13"
tags:
  - "Experiments"
  - "Educación"
  - "Cívico"
  - "Agents"
  - "Benchmark"
status: "published"
featured: false
question: "Evaluación práctica de EXP_012: Agentes Especializados en Equipamientos Universitarios y Cívicos."
idCode: "EXP_012"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-campus-civic-exp.jpg"
---

# EXP_012: Agentes Especializados en Campus y Equipamientos Cívicos

## Conclusión principal
Los agentes sectoriales aportan checklists de alto valor en control de accesos públicos, acústica de aulas y flexibilidad futura, pero siguen necesitando validación local frente a normativas autonómicas o municipales específicas.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Auditor de equipamientos universitarios y edificios cívicos (Higher Education & Civic Architect).
OBJETIVO: Evaluar un anteproyecto público frente a estándares de uso intensivo, acústica y normativa local.

INPUTS:
- Memoria y zonificación del edificio cívico/campus: [Pegar descripción y aforos]
- Horarios de uso mixto (horario lectivo vs. apertura vecinal fuera de horario): [Especificar]
- Normativa local de referencia (CTE / ordenanza municipal): [Indicar artículos clave]

OUTPUTS OBLIGATORIOS:
1. Matriz de evaluación en 4 dimensiones: Control de accesos por franja horaria, Aislamiento acústico entre recintos, Flexibilidad de particiones a 15 años, y Puntos ciegos normativos.
2. Lista de cláusulas municipales/autonómicas que requieren comprobación manual por el arquitecto responsable.
```

### 2. Configuración MCP para contraste normativo local (`mcp_civic_benchmark.json`)

```json
{
  "mcpServers": {
    "normativa-local-rag": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "./normativa_local_pdf_txt"
      ],
      "env": {
        "AUDIT_MODE": "civic_campus_strict",
        "REQUIRE_CITATION": "true"
      }
    }
  }
}
```

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, monumental stepped civic pavilion in matte ceramic and slate-navy #1A1D34 with pale mint #6EE7B7 public axis and coral-crimson #E04F5F security perimeter threshold, zero text. -->
