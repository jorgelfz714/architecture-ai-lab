---
title: "EXP_010: Revisión de Constructibilidad y Cronogramas con Agentes Senior"
titleEs: "EXP_010: Revisión de Constructibilidad y Cronogramas con Agentes Senior"
titleEn: "EXP_010: Constructability and Schedule Review with Senior Contractor Agents"
description: "Experimento comparando la capacidad de agentes especializados para detectar errores de secuencia constructiva y dependencias ocultas en paquetes previos a licitación."
category: "experiment"
lang: "es"
date: "2026-12-30"
tags:
  - "Experiments"
  - "Constructibilidad"
  - "Cronogramas"
  - "Obra"
  - "Agents"
status: "published"
featured: false
question: "Evaluación práctica de EXP_010: Revisión de Constructibilidad y Cronogramas con Agentes Senior."
idCode: "EXP_010"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-constructability-exp.jpg"
---

# EXP_010: Revisión de Constructibilidad y Cronogramas con Agentes

## Pregunta
¿Qué nivel de acierto alcanza un flujo con **Constructability Review**, **Schedule Review** y el agente **Senior Contractor** al auditar un paquete previo a obra?

## Resultados
El sistema sobresale detectando **contradicciones documentales** y **plazos de suministro irreales** cuando se le facilita el listado de partidas largas, pero requiere criterio humano de jefe de obra para evaluar logística específica de parcela y medios auxiliares.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (`Constructability Review` + `Senior Contractor`)

```text
ROL: Jefe de Obra Senior realizando revisión de constructibilidad previa a licitación.
INPUTS:
- Planos de estructura, arquitectura e instalaciones principales.
- Cronograma preliminar de obra (CSV/tabla de hitos) y listado de materiales de suministro largo (long-lead items).

TAREA:
1. Detecta contradicciones entre secuencia de montaje en planos y precedencias del cronograma.
2. Identifica partidas críticas cuyo plazo de fabricación/entrega supera la holgura disponible antes del montaje.

OUTPUTS:
- Matriz de riesgos de constructibilidad: [Partida/Zona | Conflicto Detectado | Impacto en Ruta Crítica | Acción Pre-Licitación].
- Preguntas obligatorias a resolver en junta de aclaraciones antes de adjudicar.
```

### 2. Script ejecutable en Python (`schedule_leadtime_audit.py`)

```python
import json

def audit_long_lead_items(tasks: list[dict]) -> dict:
    alerts = []
    for t in tasks:
        available_weeks = t["site_needed_week"] - t["order_week"]
        if t["lead_time_weeks"] > available_weeks:
            alerts.append({
                "item": t["item"],
                "lead_time_weeks": t["lead_time_weeks"],
                "available_weeks": available_weeks,
                "deficit_weeks": t["lead_time_weeks"] - available_weeks,
            })
    return {"total_checked": len(tasks), "critical_shortages": len(alerts), "alerts": alerts}

if __name__ == "__main__":
    sample_tasks = [
        {"item": "Carpinteria aluminio RPT", "order_week": 8, "site_needed_week": 18, "lead_time_weeks": 12},
        {"item": "Enfriadora cubierta", "order_week": 4, "site_needed_week": 20, "lead_time_weeks": 14},
    ]
    print(json.dumps(audit_long_lead_items(sample_tasks), indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, interlocking aluminum and ceramic structural schedule bars with pale mint #6EE7B7 critical path link and coral-crimson #E04F5F clash block, zero text. -->
