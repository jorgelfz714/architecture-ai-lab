---
title: "Diagrama de Planta"
titleEs: "Diagrama de Planta"
titleEn: "Plan Diagram"
description: "Genera diagramas de programa por tipo de recinto en colores planos suaves desde Revit vía MCP, manteniendo muros, cotas y geometría intactos."
category: "resource"
lang: "es"
date: "2026-12-17"
tags:
  - "Workflows"
  - "Revit"
  - "MCP"
  - "Plan Diagram"
  - "Programa"
topics:
  - "Plans & Sections"
  - "BIM & MCP"
status: "published"
featured: false
resourceType: "Skill & MCP Workflow"
downloads: 178
coverImage: "/graphics/cover-revit-plan-diagram.jpg"
---

# Diagrama de Planta

Convertir una planta técnica de Revit en un **diagrama de zonificación por tipo de recinto** suele implicar exportar a CAD o PDF y rellenar áreas manualmente en Illustrator cada vez que cambia el programa. Si se delega directamente a un modelo de imagen sin control geométrico, el resultado inventa tabiques, borra puertas o añade texturas fotorrealistas innecesarias.

Este workflow implementa el Skill **`/revit-plan-diagram`** en modo dual (**Claude App** y **Claude Code**) conectando Revit vía **MCP** con un script determinista en Python (`revit_plan_diagram.py`) que extrae **una máscara binaria por cada departamento o tipo de recinto** y verifica después que ninguna línea de muro se haya desplazado.

---

## Instalación y Uso: Modo Dual

### Modo 1 — Claude App (Desktop)

1. **Configura los MCP necesarios** en `claude_desktop_config.json` (`Settings > Developer > Edit Config`):

```json
{
  "mcpServers": {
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
    },
    "project-filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\ProyectosBIM"
      ]
    }
  }
}
```

2. **Carga el Skill** en `Customize > Plugins / Skills` adjuntando la carpeta `.claude/skills/revit-plan-diagram/` y reinicia Claude App.
3. En cualquier chat con tu modelo Revit abierto, escribe:

```text
/revit-plan-diagram Nivel 02
```

### Modo 2 — Claude Code (Terminal / IDE)

1. Crea la estructura del Skill en tu proyecto o perfil global (`~/.claude/skills/revit-plan-diagram/`):

```text
.claude/skills/revit-plan-diagram/
├── SKILL.md
└── scripts/
    └── revit_plan_diagram.py
```

2. Reinicia tu sesión de terminal (`claude`) y ejecuta:

```text
/revit-plan-diagram Nivel 02
```

---

## Especificación del Archivo `SKILL.md`

Guarda este contenido en `.claude/skills/revit-plan-diagram/SKILL.md`:

```markdown
---
name: revit-plan-diagram
description: Genera un diagrama de planta por tipo de recinto en colores planos suaves desde Revit usando máscaras por departamento y control de muros.
---

# Diagrama de Planta por Programa (/revit-plan-diagram)

## Pre-requisitos de herramientas
Requiere un conector MCP de Revit (`revit-connector`) y una herramienta/MCP de edición de imagen por máscara.
Si falta cualquiera de los dos conectores, indica qué servidor MCP falta conectar y detén la ejecución.

## Pasos (`Steps`)
1. Duplica la vista de planta del nivel indicado por el usuario, oculta anotaciones no estructurales y lee el parámetro `Department` o `Room Type` de cada recinto.
2. Exporta dos imágenes PNG a ~2000 px de ancho con el mismo encuadre exacto:
   - `plain.png`: planta limpia en línea negra sobre fondo blanco.
   - `key.png`: la misma vista con cada tipo de recinto relleno en su color plano clave (por ejemplo, verde `#00FF00` para trabajo, azul `#0000FF` para común, rojo `#FF0000` para servicio).
3. Ejecuta `python scripts/revit_plan_diagram.py masks plain.png key.png <carpeta_salida>` para generar una máscara binaria individual por cada tipo (`mask_<color>.png`) y una máscara combinada (`mask_all.png`).
4. Envía `plain.png` y las máscaras al modelo de imagen con el siguiente prompt:
   "Change only the areas marked white in the masks. Turn the masked rooms into a clean architectural plan diagram: one soft muted pastel flat colour per room type, crisp thin dark walls, zero textures or gradients, and a small clean legend with the room type names. Keep every wall, door, and edge strictly where Revit drew it."
5. Verifica la fidelidad de muros ejecutando:
   `python scripts/revit_plan_diagram.py check <carpeta_salida>/plain.png <carpeta_salida>/result.png <carpeta_salida>/mask_all.png`
6. Muestra las métricas al usuario. Si se detecta desplazamiento de líneas fuera de las máscaras, infórmalo y ofrece una segunda pasada.

## Reglas de seguridad (`Rules`)
- Trabaja SIEMPRE sobre copias de vistas; nunca modifiques la vista original ni guardes el modelo `.rvt`.
- Antes de enviar imágenes al generador externo, indica qué archivos se enviarán y espera confirmación explícita.
- Guarda cada exportación, máscara por tipo, prompt y resultado en `<nombre-modelo>-plan/run-<YYYYMMDD-HHMM>/` junto al archivo del modelo.
- Detén el proceso tras 10 minutos o 2 intentos fallidos e informa al usuario exactamente qué ocurrió.
```

---

## Script Completo: Máscaras por Tipo y Validación (`revit_plan_diagram.py`)

Guarda este script en `.claude/skills/revit-plan-diagram/scripts/revit_plan_diagram.py` (requiere `Pillow`: `pip install pillow`). Detecta automáticamente los colores clave de departamento presentes en `key.png`, genera una máscara por cada tipo más `mask_all.png` y audita la fidelidad de muros fuera de las máscaras:

```python
import json
import os
import sys
from PIL import Image, ImageChops, ImageFilter

KEY_CHANNELS = {
    "work": lambda r, g, b: g > 170 and r < 110 and b < 110,
    "public": lambda r, g, b: b > 170 and r < 110 and g < 110,
    "service": lambda r, g, b: r > 170 and g < 110 and b < 110,
    "support": lambda r, g, b: r > 170 and g > 170 and b < 110,
}


def build_program_masks(plain_path: str, key_path: str, out_dir: str) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    plain = Image.open(plain_path).convert("RGB")
    key = Image.open(key_path).convert("RGB")

    if plain.size != key.size:
        key = key.resize(plain.size, Image.Resampling.NEAREST)

    w, h = key.size
    key_px = key.load()
    masks = {name: Image.new("L", (w, h), 0) for name in KEY_CHANNELS}
    mask_px = {name: img.load() for name, img in masks.items()}
    combined = Image.new("L", (w, h), 0)
    comb_px = combined.load()
    counts = {name: 0 for name in KEY_CHANNELS}

    for y in range(h):
        for x in range(w):
            r, g, b = key_px[x, y]
            for name, pred in KEY_CHANNELS.items():
                if pred(r, g, b):
                    mask_px[name][x, y] = 255
                    comb_px[x, y] = 255
                    counts[name] += 1
                    break

    saved_masks = {}
    for name, img in masks.items():
        if counts[name] > 0:
            clean = img.filter(ImageFilter.MaxFilter(3))
            p = os.path.join(out_dir, f"mask_{name}.png")
            clean.save(p)
            saved_masks[name] = {
                "file": p,
                "coverage_pct": round((counts[name] / (w * h)) * 100, 2),
            }

    out_plain = os.path.join(out_dir, "plain.png")
    out_all = os.path.join(out_dir, "mask_all.png")
    plain.save(out_plain)
    combined.filter(ImageFilter.MaxFilter(3)).save(out_all)

    return {
        "status": "OK",
        "size": [w, h],
        "plain_saved": out_plain,
        "mask_all_saved": out_all,
        "program_masks": saved_masks,
    }


def check_wall_fidelity(plain_path: str, result_path: str, mask_all_path: str, max_drift_pct: float = 2.0) -> dict:
    plain = Image.open(plain_path).convert("L")
    result = Image.open(result_path).convert("L")
    mask = Image.open(mask_all_path).convert("L")

    if result.size != plain.size:
        result = result.resize(plain.size, Image.Resampling.LANCZOS)
    if mask.size != plain.size:
        mask = mask.resize(plain.size, Image.Resampling.NEAREST)

    diff = ImageChops.difference(plain, result)
    diff_px = diff.load()
    mask_px = mask.load()
    w, h = plain.size

    outside_total = 0
    outside_changed = 0
    for y in range(h):
        for x in range(w):
            if mask_px[x, y] < 128:
                outside_total += 1
                if diff_px[x, y] > 20:
                    outside_changed += 1

    drift_pct = round((outside_changed / outside_total) * 100, 2) if outside_total > 0 else 0.0
    return {
        "outside_pixels_checked": outside_total,
        "outside_drift_pct": drift_pct,
        "max_allowed_drift_pct": max_drift_pct,
        "verdict": "PASS" if drift_pct <= max_drift_pct else "RETRY_RECOMMENDED",
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: revit_plan_diagram.py <masks|check> ...")
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "masks" and len(sys.argv) >= 5:
        print(json.dumps(build_program_masks(sys.argv[2], sys.argv[3], sys.argv[4]), indent=2))
    elif cmd == "check" and len(sys.argv) >= 5:
        print(json.dumps(check_wall_fidelity(sys.argv[2], sys.argv[3], sys.argv[4]), indent=2))
    else:
        print("Argumentos inválidos.")
        sys.exit(1)
```

---

## Ejecución Paso a Paso en un Proyecto Real

1. **Verifica el parámetro de programa en Revit:** Asegúrate de que tus `Rooms` tengan asignado su `Department` o `Room Type` para que la vista de esquema de color genere `key.png` limpio.
2. **Invoca el Skill:** Escribe `/revit-plan-diagram Nivel 02` en **Claude App** o **Claude Code**.
3. **Aprueba el envío con máscaras:** El agente duplicará la vista, exportará `plain.png` y `key.png`, cortará una máscara por cada departamento con `revit_plan_diagram.py masks` y pedirá confirmación antes de enviar al modelo de imagen.
4. **Audita la entrega:** Al obtener `result.png`, el agente ejecutará `revit_plan_diagram.py check` y confirmará `outside_drift_pct <= 2.0` antes de guardar la lámina final.
