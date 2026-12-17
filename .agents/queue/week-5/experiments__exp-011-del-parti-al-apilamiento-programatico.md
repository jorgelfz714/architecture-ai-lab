---
title: "EXP_011: Del Esquema Rector (Parti) al Apilamiento Programático Verificado"
titleEs: "EXP_011: Del Esquema Rector (Parti) al Apilamiento Programático Verificado"
titleEn: "EXP_011: From Architectural Parti to Arithmetically Verified Stacking"
description: "Evaluación de coherencia geométrica y aritmética al pasar de una idea conceptual de proyecto a diagramas de apilamiento y test-fit sobre parcela real."
category: "experiment"
lang: "es"
date: "2027-01-06"
tags:
  - "Experiments"
  - "Parti"
  - "Stacking"
  - "Test Fit"
  - "Programación"
status: "published"
featured: false
question: "Evaluación práctica de EXP_011: Del Esquema Rector (Parti) al Apilamiento Programático Verificado."
idCode: "EXP_011"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-parti-stacking-exp.jpg"
---

# EXP_011: Del Parti al Apilamiento Programático Verificado

## Pregunta
¿Mantienen los agentes de IA la coherencia aritmética entre la idea rectora (`Parti Study`), el apilamiento vertical (`Stacking Diagram`) y los límites de ocupación (`Test Fit`)?

## Hallazgos
Sin cálculo externo en Python o hoja de cálculo, el LLM tiende a redondear superficies al alza. Al acoplar verificación aritmética determinista en cada paso, las discrepancias de programa se eliminan por completo.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Arquitecto de programación espacial y control cuantitativo de edificabilidad.
OBJETIVO: Traducir el esquema rector (Parti) a un diagrama de apilamiento por plantas (Stacking) sin desviaciones aritméticas.

INPUTS:
- Esquema rector (Parti): [Describir relación formal, patios, núcleos y accesos]
- Programa objetivo (m² útiles por uso): [Pegar tabla de usos y m²]
- Parámetros de parcela (Test Fit): [Superficie parcela m², ocupación máx. %, edificabilidad máx. m², nº plantas máx.]

OUTPUTS OBLIGATORIOS:
1. Propuesta de apilamiento planta por planta justificando el Parti.
2. Bloque JSON estricto (`stacking_plan`) con `plantas[]`, `usos{}`, `superficie_asignada_m2` y `huella_m2` para ser validado por el script Python determinista.
```

### 2. Script ejecutable en Python (`verify_stacking.py`)

```python
#!/usr/bin/env python3
"""Valida determinísticamente un apilamiento programático frente a programa y límites de parcela."""
import json
import sys

def validate_stacking(data: dict, tolerance_pct: float = 2.0) -> list[str]:
    errors = []
    site = data["site_limits"]
    target_program = data["target_program_m2"]
    assigned_totals = {use: 0.0 for use in target_program}

    total_built = 0.0
    for floor in data["floors"]:
        footprint = floor["footprint_m2"]
        if footprint > site["max_footprint_m2"]:
            errors.append(f"Planta {floor['name']}: huella {footprint} m² supera máx. {site['max_footprint_m2']} m².")
        floor_sum = sum(floor["uses_m2"].values())
        if floor_sum > footprint:
            errors.append(f"Planta {floor['name']}: suma de usos ({floor_sum} m²) excede huella ({footprint} m²).")
        total_built += floor_sum
        for use, area in floor["uses_m2"].items():
            assigned_totals[use] = assigned_totals.get(use, 0.0) + area

    if total_built > site["max_far_m2"]:
        errors.append(f"Edificabilidad total {total_built} m² supera máximo {site['max_far_m2']} m².")

    for use, target in target_program.items():
        actual = assigned_totals.get(use, 0.0)
        diff_pct = abs(actual - target) / target * 100 if target else 0.0
        if diff_pct > tolerance_pct:
            errors.append(f"Uso '{use}': asignado {actual} m² vs objetivo {target} m² (desviación {diff_pct:.1f}%).")
    return errors

if __name__ == "__main__":
    sample = {
        "site_limits": {"max_footprint_m2": 1200.0, "max_far_m2": 4800.0},
        "target_program_m2": {"publico": 1500.0, "tecnico": 2000.0, "circulacion": 800.0},
        "floors": [
            {"name": "PB", "footprint_m2": 1150.0, "uses_m2": {"publico": 950.0, "circulacion": 200.0}},
            {"name": "P1", "footprint_m2": 1100.0, "uses_m2": {"publico": 550.0, "tecnico": 350.0, "circulacion": 200.0}},
            {"name": "P2", "footprint_m2": 1050.0, "uses_m2": {"tecnico": 850.0, "circulacion": 200.0}},
            {"name": "P3", "footprint_m2": 1000.0, "uses_m2": {"tecnico": 800.0, "circulacion": 200.0}},
        ],
    }
    issues = validate_stacking(sample)
    if issues:
        print("\n".join(f"[FAIL] {i}" for i in issues))
        sys.exit(1)
    print("[PASS] Apilamiento verificado: 0 discrepancias aritméticas ni urbanísticas.")
```

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, stacked stepped ceramic and slate-navy #1A1D34 floor plates tested against a coral-crimson #E04F5F site limit frame and pale mint #6EE7B7 compliant core, zero text. -->
