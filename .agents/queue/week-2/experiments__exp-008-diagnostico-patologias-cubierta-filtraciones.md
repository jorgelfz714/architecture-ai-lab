---
title: "EXP_008: Diagnóstico Multimodal de Patologías de Cubierta y Filtraciones"
titleEs: "EXP_008: Diagnóstico Multimodal de Patologías de Cubierta y Filtraciones"
titleEn: "EXP_008: Multimodal Diagnosis of Roof Drainage and Envelope Leak Paths"
description: "Prueba empírica sobre la capacidad de agentes multimodales para rastrear recorridos de agua en cubiertas planas, desagües bloqueados y encuentros constructivos."
category: "experiment"
lang: "es"
date: "2026-12-16"
tags:
  - "Experiments"
  - "Cubiertas"
  - "Envolvente"
  - "Patologías"
  - "Multimodal"
status: "published"
featured: false
question: "Evaluación práctica de EXP_008: Diagnóstico Multimodal de Patologías de Cubierta y Filtraciones."
idCode: "EXP_008"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-roof-leak-exp.jpg"
---

# EXP_008: Diagnóstico Multimodal de Patologías de Cubierta

## Pregunta e hipótesis
**Pregunta:** ¿Pueden los modelos multimodales identificar el origen probable de una filtración y fallos de evacuación de aguas en cubiertas (`Leak Triage` + `Design Roof Drainage`) a partir de detalles constructivos?

## Hallazgos clave
- **Qué funcionó:** alta eficacia al detectar ausencia de rebosaderos de emergencia cuando el sumidero principal se obstruye y errores evidentes de solape en láminas impermeabilizantes.
- **Limitación:** incapacidad para calcular pendientes reales o caudales pluviales sin datos topográficos explícitos; exige validación determinista.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (`Leak Triage` + `Design Roof Drainage`)

```text
ROL: Perito técnico especialista en patologías de cubiertas planas e impermeabilización.
INPUTS:
- Plano de pendientes y ubicación de sumideros/rebosaderos.
- Detalles constructivos de encuentros con petos, lucernarios o juntas de dilatación.
- Pluviometría de diseño [mm/h] y superficie tributaria de cada faldón [m²].

TAREA:
1. Rastrea posibles puntos de estancamiento, contra-pendientes o recorridos capilares bajo lámina.
2. Verifica que cada paño cuente con rebosadero de emergencia independiente si se obstruye el sumidero principal.

OUTPUTS:
- Diagnóstico por zonas: [Punto de riesgo | Mecanismo de filtración probable | Verificación requerida en obra].
- Alerta explícita de cálculo hidráulico pendiente de validación determinista.
```

### 2. Script ejecutable en Python (`roof_drainage_check.py`)

```python
import json

def check_roof_drainage(area_m2: float, rainfall_mm_h: float, scuppers_count: int, overflow_present: bool) -> dict:
    # Caudal pluvial aproximado en litros/segundo: Q = (Area * Intensidad_mm_h) / 3600
    flow_l_s = (area_m2 * rainfall_mm_h) / 3600.0
    capacity_per_drain_l_s = 4.5  # capacidad nominal conservadora sumidero estándar DN100
    total_capacity_l_s = scuppers_count * capacity_per_drain_l_s
    return {
        "tributary_area_m2": area_m2,
        "design_flow_l_s": round(flow_l_s, 2),
        "installed_capacity_l_s": round(total_capacity_l_s, 2),
        "hydraulic_margin_ok": total_capacity_l_s >= flow_l_s,
        "overflow_scupper_ok": overflow_present,
        "critical_alert": not (total_capacity_l_s >= flow_l_s and overflow_present),
    }

if __name__ == "__main__":
    print(json.dumps(check_roof_drainage(420.0, 90.0, 2, False), indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, sloped satin-matte ceramic roof assembly with slate-navy #1A1D34 perimeter parapet, pale mint #6EE7B7 drainage channel and coral-crimson #E04F5F fault marker at blocked scupper, zero text. -->
