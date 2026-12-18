---
title: "Diseño de Estacionamientos"
titleEs: "Diseño de Estacionamientos"
titleEn: "Parking Layout"
description: "Calcula el módulo plaza-pasillo-plaza, la retícula estructural de pilares, el desarrollo de rampas y las plazas accesibles antes de trazar la planta."
category: "work"
lang: "es"
date: "2026-12-17"
tags:
  - "Tools"
  - "Parking"
  - "Estructura"
  - "Rampas"
  - "Accesibilidad"
topics:
  - "Plans & Sections"
  - "Site & Urban"
status: "published"
featured: false
downloads: 192
coverImage: "/graphics/cover-parking-layout-tool.jpg"
---

# Diseño de Estacionamientos

El estacionamiento suele dibujarse al final, encajado en lo que sobró bajo el edificio, y entonces el conteo de plazas no alcanza. En realidad funciona al revés: **la plaza y el pasillo fijan el módulo; el módulo fija la retícula de pilares; y la retícula es una decisión estructural que debe cerrarse antes de proyectar las plantas superiores**.

Esta herramienta implementa el Skill **`/design-parking-layout`** en modo dual (**Claude App** y **Claude Code**) integrando un script determinista en Python (`parking_module_calc.py`) para calcular aritmética exacta de módulos (90°, 60° y 45°), distancia libre entre pilares, longitud real de rampas con transiciones y balance de plazas frente al mínimo normativo.

---

## Instalación y Uso: Modo Dual

### Modo 1 — Claude App (Desktop)

1. **Conecta los MCP del estudio** en `claude_desktop_config.json` (`Settings > Developer > Edit Config`):

```json
{
  "mcpServers": {
    "project-filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\ProyectosBIM"
      ]
    },
    "revit-connector": {
      "command": "uv",
      "args": [
        "run",
        "--with",
        "mcp[cli]",
        "mcp",
        "run",
        "C:\\RevitMCP\\server.py"
      ]
    }
  }
}
```

2. **Carga el Skill** en `Customize > Plugins / Skills` adjuntando `.claude/skills/design-parking-layout/` y reinicia Claude App.
3. En cualquier chat del proyecto, escribe:

```text
/design-parking-layout 2 sótanos, losa 54m x 36m, 140 plazas objetivo
```

### Modo 2 — Claude Code (Terminal / IDE)

1. Crea la carpeta del Skill en `.claude/skills/design-parking-layout/`:

```text
.claude/skills/design-parking-layout/
├── SKILL.md
└── scripts/
    └── parking_module_calc.py
```

2. Inicia tu sesión (`claude`) y ejecuta:

```text
/design-parking-layout 2 sótanos, losa 54m x 36m, 140 plazas objetivo
```

---

## Especificación del Archivo `SKILL.md`

Guarda este contenido en `.claude/skills/design-parking-layout/SKILL.md`:

```markdown
---
name: design-parking-layout
description: Diseña la retícula de estacionamientos desde el módulo plaza-pasillo-plaza, desarrollo de rampas, plazas accesibles y conteo por nivel.
---

# Diseño de Estacionamientos (/design-parking-layout)

## Pasos (`Steps`)
1. **Fijar estándares y objetivo:** Solicita en un solo mensaje: número de plazas requerido, ordenanza aplicable (dimensiones de plaza, ancho de pasillo según ángulo, pendiente máxima de rampa, transiciones y gálibo libre), dotación accesible, dimensiones de la losa, altura entre plantas (`floor-to-floor`) y si la retícula estructural superior es fija o libre.
2. **Resolver el módulo y la retícula:** Ejecuta `python scripts/parking_module_calc.py` para calcular `plaza + pasillo + plaza`, número de plazas entre pilares (2 o 3 por crujía) y pérdida residual en bordes para 90°, 60° y 45°. Reporta la retícula como propuesta al ingeniero estructural con su costo en plazas si cambia.
3. **Ajustar la rampa contra la altura libre:** Calcula la longitud total de rampa incluyendo pendientes de transición superior e inferior (`8%–10%` en transición, `15%–16%` en tramo central según norma), verifica si es unidireccional o bidireccional y revisa el gálibo bajo rampa en toda la ruta accesible.
4. **Ubicar plazas accesibles primero:** Sitúa el cupo accesible junto al núcleo de ascensores/acceso con su pasillo de transferencia, evitando cruces peligrosos con el vial principal y pendientes no permitidas.
5. **Cuantificar el costo de cada restricción:** Entrega una tabla por nivel (`Estándar | Compactas | Tándem | Accesibles | Total`) detallando cuántas plazas consumen rampa, pilares, núcleos y fondos de saco.
6. **Declarar alcance pendiente:** Lista explícitamente ventilación mecánica/natural, drenaje y sectorización contra incendios indicando qué especialista los asume.

## Reglas de seguridad (`Rules`)
- Nunca coloques un pilar dentro de una plaza ni reduzcas el ancho de pasillo por debajo de la norma citada.
- Ejecuta siempre `python scripts/parking_module_calc.py` antes de proponer una retícula o conteo de plazas.
- Distingue claramente entre plazas alcanzadas en geometría real y déficit que requiere un sótano adicional o cambio de ángulo.
```

---

## Script Completo: Calculadora de Módulo, Retícula y Rampa (`parking_module_calc.py`)

Guarda este script en `.claude/skills/design-parking-layout/scripts/parking_module_calc.py`. Calcula de forma determinista el ancho de módulo por ángulo, el espaciamiento óptimo entre pilares, la longitud real de rampa con transiciones y la capacidad estimada por nivel:

```python
import json
import math
import sys

ANGLE_PRESETS = {
    90: {"aisle_m": 6.00, "stall_depth_m": 5.00, "stall_width_m": 2.50},
    60: {"aisle_m": 4.80, "stall_depth_m": 5.30, "stall_width_m": 2.89},
    45: {"aisle_m": 3.80, "stall_depth_m": 4.95, "stall_width_m": 3.54},
}


def compute_parking_layout(
    plate_length_m: float,
    plate_width_m: float,
    levels: int,
    floor_to_floor_m: float,
    target_stalls: int,
    ramp_slope_pct: float = 15.0,
    column_width_m: float = 0.50,
    bays_per_span: int = 3,
) -> dict:
    # Longitud de rampa con dos transiciones de 3.5 m al 50% de pendiente
    trans_len = 3.5
    trans_rise = trans_len * (ramp_slope_pct / 200.0) * 2
    rem_rise = max(0.0, floor_to_floor_m - trans_rise)
    main_len = rem_rise / (ramp_slope_pct / 100.0)
    total_ramp_len = round(trans_len * 2 + main_len, 2)

    # Estimación de área perdida por rampa + núcleos por nivel (m2 aprox.)
    ramp_footprint_m2 = total_ramp_len * 6.5 if levels > 1 else 0.0

    options = []
    for angle, cfg in ANGLE_PRESETS.items():
        module_w = round(cfg["stall_depth_m"] * 2 + cfg["aisle_m"], 2)
        modules_fit = int(plate_width_m // module_w)
        leftover_w = round(plate_width_m - modules_fit * module_w, 2)

        col_span_m = round(bays_per_span * cfg["stall_width_m"] + column_width_m, 2)
        usable_len_m = max(0.0, plate_length_m - 6.0)  # giro en cabeceras
        stalls_per_row = int(usable_len_m // cfg["stall_width_m"])
        raw_per_level = modules_fit * 2 * stalls_per_row

        # Descuento conservador por rampa, núcleos y accesibilidad
        ramp_loss = math.ceil(ramp_footprint_m2 / 24.0) + 4
        net_per_level = max(0, raw_per_level - ramp_loss)
        total_net = net_per_level * levels

        options.append({
            "angle_deg": angle,
            "module_width_m": module_w,
            "modules_across_plate": modules_fit,
            "residual_edge_m": leftover_w,
            "recommended_col_span_m": col_span_m,
            "net_stalls_per_level": net_per_level,
            "total_net_stalls": total_net,
            "delta_vs_target": total_net - target_stalls,
            "meets_target": total_net >= target_stalls,
        })

    return {
        "plate_m": [plate_length_m, plate_width_m],
        "levels": levels,
        "floor_to_floor_m": floor_to_floor_m,
        "ramp_length_with_transitions_m": total_ramp_len,
        "target_stalls": target_stalls,
        "options_by_angle": options,
    }


if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Uso: parking_module_calc.py <largo_m> <ancho_m> <niveles> <altura_planta_m> <objetivo_plazas>")
        sys.exit(1)
    res = compute_parking_layout(
        float(sys.argv[1]),
        float(sys.argv[2]),
        int(sys.argv[3]),
        float(sys.argv[4]),
        int(sys.argv[5]),
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
```

---

## Ejecución Paso a Paso en un Proyecto Real

1. **Reúne los 5 datos base:** dimensiones de losa (`largo x ancho`), número de sótanos/niveles, altura libre entre pisos, ordenanza local y objetivo de plazas.
2. **Corre el cálculo determinista:** El agente ejecutará `python scripts/parking_module_calc.py 54 36 2 3.4 140` para comparar 90°, 60° y 45° y proponer la luz estructural exacta entre pilares (`recommended_col_span_m`).
3. **Valida rampa y accesibilidad:** Verifica que `ramp_length_with_transitions_m` quepa sin bloquear la entrada ni invadir el gálibo de la ruta accesible.
4. **Entrega tabla de balance:** Emite la tabla por nivel y el reporte de coordinación estructural antes de modelar los niveles superiores en Revit.
