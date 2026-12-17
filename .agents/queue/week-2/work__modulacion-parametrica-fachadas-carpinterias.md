---
title: "Modulación Paramétrica de Fachadas y Encuentros de Carpintería"
titleEs: "Modulación Paramétrica de Fachadas y Encuentros de Carpintería"
titleEn: "Parametric Facade Panelization and Window Perimeter Detailing Tool"
description: "Utilidad de cálculo para dividir alzados en módulos repetitivos, absorber sobrantes geométricos y ordenar las capas de instalación de huecos exteriores."
category: "work"
lang: "es"
date: "2026-12-16"
tags:
  - "Tools"
  - "Fachadas"
  - "Envolvente"
  - "Paramétrico"
  - "Detalles"
status: "published"
featured: false
coverImage: "/graphics/cover-facade-module-tool.jpg"
---

# Modulación Paramétrica de Fachadas y Encuentros de Carpintería

Dividir un alzado en paneles industrializados requiere resolver desde el primer día dónde se absorbe el residuo dimensional y cómo se secuencia la instalación de vierteaguas, jambas y dinteles (**Facade Module** + **Design Window Perimeter**).

## Capacidades del módulo
1. **Optimización de despiece:** evalúa 3 alternativas de modulación (módulo fijo + remate en esquina, ajuste uniforme o junta variable) minimizando piezas especiales.
2. **Secuencia de encuentro en hueco:** ordena las capas de estanqueidad en antepecho, jamba y dintel siguiendo el orden real de montaje en obra.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (`Facade Module` + `Design Window Perimeter`)

```text
ROL: Especialista en fachadas industrializadas y detalle constructivo de envolvente.
INPUTS:
- Longitud total de paño de fachada [mm] y altura entre forjados [mm].
- Ancho comercial estándar de panel [mm] y rango admisible de junta [mm].
- Sistema de carpintería (aluminio RPT / muro cortina / prefabricado) y espesor de aislamiento exterior.

TAREA:
1. Calcula 3 opciones de despiece minimizando piezas especiales de remate en esquina.
2. Secuencia el montaje por capas del encuentro en hueco (antepecho, jamba, dintel) garantizando evacuación de agua hacia el exterior.

OUTPUTS:
- Tabla comparativa de modulación: [Opción | Nº Módulos Estándar | Ancho Remate [mm] | Junta [mm] | Desperdicio %].
- Lista ordenada de instalación en obra (paso 1 a N) con puntos críticos de sellado.
```

### 2. Script ejecutable en Python (`facade_panelizer.py`)

```python
import json
import math

def evaluate_panelization(facade_length_mm: float, target_module_mm: float, joint_mm: float = 12.0) -> list[dict]:
    options = []
    # Opción A: módulo fijo + remate en extremos
    n_std = math.floor((facade_length_mm - joint_mm) / (target_module_mm + joint_mm))
    used = n_std * target_module_mm + (n_std + 1) * joint_mm
    rem_total = facade_length_mm - used
    options.append({
        "strategy": "Modulo fijo + remates simetricos",
        "standard_panels": n_std,
        "panel_width_mm": target_module_mm,
        "end_piece_mm": round(rem_total / 2, 1),
        "joint_mm": joint_mm,
    })
    # Opción B: ajuste uniforme de ancho de panel
    n_eq = max(1, round((facade_length_mm - joint_mm) / (target_module_mm + joint_mm)))
    eq_panel = (facade_length_mm - (n_eq + 1) * joint_mm) / n_eq
    options.append({
        "strategy": "Ajuste uniforme sin remates",
        "standard_panels": n_eq,
        "panel_width_mm": round(eq_panel, 1),
        "end_piece_mm": round(eq_panel, 1),
        "joint_mm": joint_mm,
    })
    return options

if __name__ == "__main__":
    print(json.dumps(evaluate_panelization(24600, 1200, 12), indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, crisp matte off-white ceramic facade elevation relief with modular panel seams, slate-navy #1A1D34 window reveal frames, frosted periwinkle-blue #7C9CE5 panel datum and tiny amber #EA7A1C alignment pin, zero text. -->
