---
title: "Calculadora de Núcleos Verticales, Estacionamientos y Plenos Técnicos"
titleEs: "Calculadora de Núcleos Verticales, Estacionamientos y Plenos Técnicos"
titleEn: "Vertical Core Ratio, Parking Layout, and Ceiling Plenum Calculator"
description: "Herramienta de predimensionado rápido (**Design Core** + **Design Parking Layout** + **Design Ceiling**) para optimizar la eficiencia de planta desde el primer boceto."
category: "work"
lang: "es"
date: "2027-01-27"
tags:
  - "Tools"
  - "Núcleos"
  - "Parking"
  - "Instalaciones"
  - "Eficiencia"
status: "published"
featured: false
coverImage: "/graphics/cover-core-parking-tool.jpg"
---

# Calculadora de Núcleos, Estacionamientos y Plenos Técnicos

Dimensionar mal el núcleo central, los radios de giro de rampas o la altura libre de falso techo obliga a reestructurar el edificio entero.

## Cálculos integrados
- **Ratio de núcleo (`Design Core`):** porcentaje real de ascensores, escaleras y patinillos sobre planta tipo.
- **Trazado de garaje (`Design Parking Layout`):** modulación de crujías estructurales compatible con plazas, pasillos de maniobra y rampas.
- **Altura de falso techo (`Design Ceiling`):** reserva real para conductos principales, descuelgues de vigas y luminarias.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Especialista en eficiencia de planta, núcleos verticales y predimensionado técnico.
TAREA: Evaluar la eficiencia de planta tipo, modulación de aparcamiento y reserva de pleno de falso techo.

INPUTS:
- Superficie construida de planta tipo (m²) y m² de núcleo (escaleras, ascensores, patinillos): [Indicar datos]
- Crujía estructural propuesta en sótano (m x m) y número de plazas objetivo: [Indicar datos]
- Altura entre forjados (m), canto de viga (m) y diámetro/alto máximo de conducto HVAC (m): [Indicar datos]

OUTPUTS OBLIGATORIOS:
1. Ratio real de núcleo (%) y comparativa frente al rango óptimo de eficiencia (14%–18%).
2. Validación de crujía estructural para plazas de 2,50 × 5,00 m + carril de 6,00 m.
3. Altura libre neta resultante tras descontar estructura + pleno MEP + luminarias.
```

### 2. Script ejecutable en Python (`core_parking_plenum_calc.py`)

```python
#!/usr/bin/env python3
"""Calculadora rápida de ratio de núcleo, modulación de garaje y altura libre con pleno."""
import json

def evaluate_floor_efficiency(
    gross_floor_m2: float,
    core_m2: float,
    bay_width_m: float,
    floor_to_floor_m: float,
    beam_depth_m: float,
    hvac_duct_m: float,
    lighting_zone_m: float = 0.12,
) -> dict:
    core_ratio_pct = round((core_m2 / gross_floor_m2) * 100, 2)
    stalls_per_bay = int(bay_width_m // 2.50)
    bay_waste_m = round(bay_width_m - (stalls_per_bay * 2.50), 2)
    net_clear_height_m = round(floor_to_floor_m - beam_depth_m - hvac_duct_m - lighting_zone_m, 2)
    return {
        "core_ratio_pct": core_ratio_pct,
        "core_status": "OPTIMO" if 12.0 <= core_ratio_pct <= 18.0 else "REVISAR",
        "parking_stalls_per_bay": stalls_per_bay,
        "parking_bay_waste_m": bay_waste_m,
        "net_clear_height_m": net_clear_height_m,
        "ceiling_status": "OK" if net_clear_height_m >= 2.70 else "ALERTA_ALTURA_LIBRE",
    }

if __name__ == "__main__":
    result = evaluate_floor_efficiency(
        gross_floor_m2=1200.0,
        core_m2=185.0,
        bay_width_m=7.80,
        floor_to_floor_m=3.80,
        beam_depth_m=0.45,
        hvac_duct_m=0.40,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, precision architectural floor plate with central slate-navy #1A1D34 vertical core, milled aluminum parking bays below and frosted periwinkle-blue #7C9CE5 ceiling plenum plane with tiny amber #EA7A1C pin, zero text. -->
