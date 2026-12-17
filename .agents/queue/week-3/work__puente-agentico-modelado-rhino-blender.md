---
title: "Puente Agéntico para Modelado Paramétrico en Rhino y Blender"
titleEs: "Puente Agéntico para Modelado Paramétrico en Rhino y Blender"
titleEn: "Agentic Bridge for Parametric Modeling in Rhino 3D and Blender via MCP"
description: "Arquitectura de control por lenguaje natural sobre geometría NURBS, mallas y materiales conectando asistentes de IA con Rhino MCP y Blender MCP."
category: "work"
lang: "es"
date: "2026-12-23"
tags:
  - "Tools"
  - "Rhino"
  - "Blender"
  - "MCP"
  - "Paramétrico"
status: "published"
featured: false
coverImage: "/graphics/cover-rhino-blender-mcp-tool.jpg"
---

# Puente Agéntico para Modelado Paramétrico en Rhino y Blender

Integrar **Rhino MCP** y **Blender MCP** permite delegar tareas repetitivas de creación geométrica, limpieza de capas, asignación de materiales y preparación de escenas sin abandonar la precisión paramétrica.

## Casos de uso verificados
- Generación rápida de masas de estudio y envolventes NURBS en Rhino mediante instrucciones acotadas.
- Organización automática de colecciones, materiales PBR e iluminación de estudio en Blender para pruebas volumétricas.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado para puente Rhino + Blender MCP

```text
ROL: Especialista en modelado computacional NURBS y visualización arquitectónica vía MCP.
INPUTS:
- Programa volumétrico (dimensiones de masa base [m], altura de planta [m], número de niveles).
- Esquema de capas estándar del estudio (01_MASA, 02_FORJADOS, 03_ENVOLVENTE, 04_ENTORNO).
- Paleta de materiales PBR objetivo para escena de estudio en Blender.

TAREA:
1. En Rhino MCP: genera las masas NURBS por niveles en sus capas normalizadas y exporta malla limpia.
2. En Blender MCP: importa la geometría, agrupa por colecciones, asigna materiales PBR mates e ilumina con luz de estudio difusa.

OUTPUTS:
- Log de objetos creados con UUID y capa asignada.
- Confirmación de bounding box y verificación de unidades en metros.
```

### 2. Configuración MCP unificada (`mcp_rhino_blender.json`)

```json
{
  "mcpServers": {
    "rhino-mcp": {
      "command": "uvx",
      "args": ["rhino-mcp"],
      "env": {
        "RHINO_HOST": "127.0.0.1",
        "RHINO_PORT": "1999",
        "UNITS": "meters"
      }
    },
    "blender-mcp": {
      "command": "uvx",
      "args": ["blender-mcp"],
      "env": {
        "BLENDER_HOST": "127.0.0.1",
        "BLENDER_PORT": "9876"
      }
    }
  }
}
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, twin sculpted off-white ceramic NURBS curved shell and faceted slate-navy #1A1D34 mesh volume linked by milled aluminum rails and frosted periwinkle-blue #7C9CE5 bridge plate with tiny amber #EA7A1C pin, zero text. -->
