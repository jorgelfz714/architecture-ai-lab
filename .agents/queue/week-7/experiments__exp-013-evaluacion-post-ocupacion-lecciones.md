---
title: "EXP_013: Evaluación Post-Ocupación y Memoria Técnica Reutilizable del Estudio"
titleEs: "EXP_013: Evaluación Post-Ocupación y Memoria Técnica Reutilizable del Estudio"
titleEn: "EXP_013: Post-Occupancy Evaluation and Reusable Studio Institutional Memory"
description: "Experimento sobre cómo convertir encuestas post-ocupación e incidencias de obra en conocimiento estructurado consultable en proyectos futuros."
category: "experiment"
lang: "es"
date: "2027-01-20"
tags:
  - "Experiments"
  - "Post-Ocupación"
  - "POE"
  - "Gestión del Conocimiento"
  - "Estudio"
status: "published"
featured: false
question: "Evaluación práctica de EXP_013: Evaluación Post-Ocupación y Memoria Técnica Reutilizable del Estudio."
idCode: "EXP_013"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-poe-lessons-exp.jpg"
---

# EXP_013: Evaluación Post-Ocupación y Memoria Técnica del Estudio

## Pregunta
¿Cómo evitar que el aprendizaje de obra y post-ocupación (**Post-Occupancy Evaluation** + **Lessons Learned**) se pierda en carpetas olvidadas?

## Hallazgo
Al indexar cada incidencia en formato estructurado (*Causa raíz + Detalle afectado + Regla preventiva para `CLAUDE.md`*), los errores recurrentes dejan de repetirse en encargos posteriores.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Gestor de conocimiento técnico y calidad post-ocupación (POE & Lessons Learned).
TAREA: Transformar una incidencia de obra o hallazgo post-ocupación en una regla preventiva reutilizable.

INPUTS:
- Descripción de la incidencia o encuesta POE: [Pegar reporte o queja de usuario/obra]
- Partida o detalle constructivo afectado: [ej. Encuentro de cubierta plana con peto]
- Fase en la que se originó el problema: [Diseño | Especificación | Ejecución | Mantenimiento]

OUTPUTS OBLIGATORIOS (JSON estricto):
- `id`: Código correlativo (ej. `LL-014`)
- `causa_raiz`: Explicación técnica concisa
- `detalle_afectado`: Elemento constructivo o sistema
- `regla_preventiva`: Regla imperativa de una línea lista para añadir a `CLAUDE.md` o `SKILL.md`
```

### 2. Script ejecutable en Python (`index_lessons_learned.py`)

```python
#!/usr/bin/env python3
"""Indexa lecciones aprendidas de obra/POE y compila reglas preventivas para el estudio."""
import json
from pathlib import Path

DB_PATH = Path("lessons_learned.json")
RULES_MD = Path("STUDIO_PREVENTIVE_RULES.md")

def add_lesson(lesson: dict) -> None:
    records = json.loads(DB_PATH.read_text(encoding="utf-8")) if DB_PATH.exists() else []
    records.append(lesson)
    DB_PATH.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")

    lines = ["# Reglas Preventivas del Estudio (POE + Obra)\n"]
    for rec in records:
        lines.append(f"- **[{rec['id']} | {rec['detalle_afectado']}]** {rec['regla_preventiva']} *(Causa raíz: {rec['causa_raiz']})*")
    RULES_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] {len(records)} reglas compiladas en {RULES_MD}")

if __name__ == "__main__":
    add_lesson({
        "id": "LL-001",
        "causa_raiz": "Falta de espacio para registro de válvulas en falso techo continuo",
        "detalle_afectado": "Falso techo continuo en pasillos técnicos",
        "regla_preventiva": "Incluir trampilla registrable 60x60 cm acotada en plano junto a cada colector o compuerta.",
    })
```

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, closed-loop circular ceramic and aluminum feedback ring linking a slate-navy #1A1D34 built block with a new prototype across pale mint #6EE7B7 and coral-crimson #E04F5F index pins, zero text. -->
