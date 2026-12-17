---
title: "Reconciliación Programa–Presupuesto y Estimador de Honorarios por Fase"
titleEs: "Reconciliación Programa–Presupuesto y Estimador de Honorarios por Fase"
titleEn: "Program-Budget Reconciliation and Phased Architectural Fee Estimator"
description: "Utilidad financiera para estudios (**Budget Reconciliation** + **Fee Estimator** + **Value Engineering**) que alinea alcance, coste de obra y dedicación."
category: "work"
lang: "es"
date: "2027-01-20"
tags:
  - "Tools"
  - "Presupuesto"
  - "Honorarios"
  - "Gestión"
  - "Value Engineering"
status: "published"
featured: false
coverImage: "/graphics/cover-budget-fee-tool.jpg"
---

# Reconciliación Programa–Presupuesto y Estimador de Honorarios

Cuando el programa pedido por el cliente excede el presupuesto disponible en un 30%, la herramienta clasifica partidas de ajuste en **aceptar sin impacto espacial**, **alternativa técnica** o **bloquear por pérdida de calidad**.

## Estimación en cuatro frentes
Calcula honorarios cruzando porcentaje de PEM, superficie construida, horas por fase y complejidad tipológica.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Director técnico-financiero de estudio de arquitectura (Budget Reconciliation & Fee Estimator).
TAREA: Reconciliar un programa que excede el presupuesto objetivo y calcular honorarios por fase.

INPUTS:
- PEM objetivo del cliente vs. estimación actual: [ej. 2.400.000 € vs. 3.120.000 €]
- Partidas susceptibles de ajuste (Value Engineering): [Listar sistemas, acabados o superficies]
- Superficie construida total y complejidad tipológica: [ej. 1.800 m², uso terciario/técnico]

OUTPUTS OBLIGATORIOS:
1. Clasificación de cada ajuste en 3 categorías:
   - `Aceptar sin impacto espacial`
   - `Alternativa técnica equivalente`
   - `Bloquear por pérdida de calidad arquitectónica`
2. Tabla de honorarios por fase (Anteproyecto, Básico, Ejecución, Dirección de Obra) cruzando % sobre PEM y horas estimadas de equipo.
```

### 2. Script ejecutable en Python (`reconcile_budget_fees.py`)

```python
#!/usr/bin/env python3
"""Reconciliación de presupuesto PEM y estimador de honorarios por fase."""
import json

PHASE_WEIGHTS = {
    "Anteproyecto": 0.15,
    "Proyecto Básico": 0.25,
    "Proyecto de Ejecución": 0.35,
    "Dirección de Obra": 0.25,
}

def compute_reconciliation(target_pem: float, current_pem: float, adjustments: list[dict], fee_pct: float = 0.085) -> dict:
    accepted_savings = sum(a["saving_eur"] for a in adjustments if a["status"] != "BLOCK")
    reconciled_pem = current_pem - accepted_savings
    total_fee = target_pem * fee_pct
    phases = {phase: round(total_fee * w, 2) for phase, w in PHASE_WEIGHTS.items()}
    return {
        "target_pem_eur": target_pem,
        "reconciled_pem_eur": round(reconciled_pem, 2),
        "remaining_gap_eur": round(reconciled_pem - target_pem, 2),
        "estimated_total_fee_eur": round(total_fee, 2),
        "fees_by_phase_eur": phases,
    }

if __name__ == "__main__":
    sample_adjustments = [
        {"item": "Sustitución carpintería serie estándar", "saving_eur": 140000, "status": "ALT_TECH"},
        {"item": "Optimización falso techo zonas técnicas", "saving_eur": 95000, "status": "ACCEPT"},
        {"item": "Reducción aislamiento acústico fachada", "saving_eur": 110000, "status": "BLOCK"},
    ]
    print(json.dumps(compute_reconciliation(2400000, 2700000, sample_adjustments), indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, precision stepped aluminum and matte ceramic balance bars calibrated with a frosted periwinkle-blue #7C9CE5 datum slider and tiny amber #EA7A1C equilibrium pin, zero text. -->
