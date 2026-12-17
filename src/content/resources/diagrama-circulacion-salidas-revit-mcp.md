---
title: "Skill de Circulación y Salidas en Revit: Flujo Dual en Claude App y Claude Code"
titleEs: "Skill de Circulación y Salidas en Revit: Flujo Dual en Claude App y Claude Code"
titleEn: "Revit Circulation and Exit Routes Skill: Dual Setup in Claude App and Claude Code"
description: "Workflow completo con MCP de Revit, generación de máscaras binarias y validación de fidelidad geométrica para dibujar flujos de circulación y evacuación sin alterar la geometría del proyecto."
category: "resource"
lang: "es"
date: "2026-12-17"
tags:
  - "Workflows"
  - "Revit"
  - "MCP"
  - "Claude Code"
  - "Circulación"
topics:
  - "Plans & Sections"
  - "BIM & MCP"
status: "published"
featured: true
resourceType: "Skill & MCP Workflow"
downloads: 198
coverImage: "/graphics/cover-revit-circulation-skill.jpg"
---

# Skill de Circulación y Salidas en Revit: Flujo Dual en Claude App y Claude Code

Producir diagramas limpios de **circulación principal y rutas de salida** directamente desde una planta de Revit suele fallar por dos razones opuestas: o se redibuja manualmente en Illustrator cada vez que cambia un tabique, o se envía la planta completa a un modelo de imagen generativo que termina deformando muros, puertas y escaleras.

Este workflow resuelve el problema mediante un **Skill reutilizable** (`/revit-circulation-diagram`) diseñado para funcionar tanto en **Claude App (Desktop)** como en **Claude Code (Terminal / IDE)**, combinando:
1. **Conexión MCP a Revit** para duplicar vistas sin tocar el modelo original.
2. **Script determinista en Python** (`revit_circulation_masks.py`) para extraer máscaras exactas de pasillos y núcleos verticales, y medir después si la IA respetó el 100% de la geometría exterior a la máscara.

> **Aviso técnico:** Esta herramienta genera diagramas gráficos para explicar el esquema de recorridos y salidas; **no sustituye** el cálculo normativo de evacuación ni la verificación del arquitecto responsable.

---

## Instalación y Uso: Modo Dual

### Modo 1 — Claude App (Desktop)

Pensado para trabajar desde la aplicación de escritorio sin usar terminal en el día a día.

1. **Conecta los MCP necesarios** en tu archivo `claude_desktop_config.json` (`Settings > Developer > Edit Config`):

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

2. **Carga el Skill** desde `Customize > Skills / Plugins` en la app adjuntando la carpeta `.claude/skills/revit-circulation-diagram/` (descrita más abajo) y reinicia Claude App.
3. En cualquier chat con tu modelo de Revit abierto, escribe:

```text
/revit-circulation-diagram Nivel 01
```

### Modo 2 — Claude Code (Terminal / IDE)

Pensado para ejecutar el flujo completo desde consola o desde tu editor con acceso directo al sistema de archivos y Python.

1. Crea la carpeta del Skill en tu proyecto o en tu perfil global (`~/.claude/skills/revit-circulation-diagram/`):

```text
.claude/skills/revit-circulation-diagram/
├── SKILL.md
└── scripts/
    └── revit_circulation_masks.py
```

2. Inicia o reinicia tu sesión en terminal (`claude`) y lanza el comando:

```text
/revit-circulation-diagram Nivel 01
```

---

## Qué Contiene el Archivo `SKILL.md`

Guarda este bloque íntegro en `.claude/skills/revit-circulation-diagram/SKILL.md`. Define los **pre-requisitos MCP**, los **pasos exactos (`Steps`)** y las **reglas de seguridad (`Rules`)**:

```markdown
---
name: revit-circulation-diagram
description: Genera diagramas de circulación y flechas de salida únicamente sobre pasillos y escaleras de una planta Revit usando máscaras estrictas.
---

# Circulación y Salidas en Planta (/revit-circulation-diagram)

## Pre-requisitos de herramientas
Requiere un conector MCP de Revit activo (`revit-connector`) y una herramienta/MCP de edición de imagen por máscara.
Si falta cualquiera de los dos conectores, indica exactamente qué servidor MCP falta conectar y detén la ejecución.

## Pasos (`Steps`)
1. Duplica la vista de planta del nivel indicado por el usuario, oculta anotaciones/cotas no estructurales e identifica pasillos, vestíbulos, escaleras y salidas a partir de los nombres de habitación (`Rooms`) y elementos de escalera.
2. Exporta dos imágenes PNG exactamente al mismo encuadre y resolución:
   - `plain.png`: planta limpia en blanco y negro/grises.
   - `key.png`: la misma vista con pasillos en color plano verde (`#00FF00`) y escaleras/salidas en azul (`#0000FF`), resto en blanco.
3. Ejecuta `python scripts/revit_circulation_masks.py masks plain.png key.png <carpeta_salida>` para generar `mask.png` (blanco en pasillos/escaleras, negro en el resto).
4. Envía `plain.png` y `mask.png` al modelo de imagen con el siguiente prompt:
   "Change only the area that is white in the mask image. Draw clean directional circulation arrows along the main corridors pointing toward every stair and exit. Keep all walls, doors, and room outlines strictly where Revit drew them. Tint non-circulation rooms in very pale neutral gray."
5. Verifica el resultado ejecutando:
   `python scripts/revit_circulation_masks.py check <carpeta_salida>/plain.png <carpeta_salida>/result.png <carpeta_salida>/mask.png`
6. Muestra al usuario las métricas de preservación de muros. Si se detecta desplazamiento de líneas fuera de la máscara, infórmalo y ofrece una segunda pasada.
7. Recuerda al usuario que se trata de un diagrama explicativo y no de una verificación normativa de código.

## Reglas de seguridad (`Rules`)
- Trabaja SIEMPRE sobre copias de vistas; nunca modifiques la vista original ni guardes cambios sobre el `.rvt`.
- Antes de enviar imágenes al generador externo, informa al usuario qué archivos se enviarán y espera confirmación.
- Guarda cada exportación, máscara, prompt y resultado en `<nombre-modelo>-circ/run-<YYYYMMDD-HHMM>/` junto al archivo del modelo.
- Detén el proceso tras 2 intentos fallidos de generación y reporta la causa exacta.
```

---

## Script Completo: Generación de Máscaras y Control de Muros (`revit_circulation_masks.py`)

Guarda este script en `.claude/skills/revit-circulation-diagram/scripts/revit_circulation_masks.py` (requiere únicamente `Pillow`: `pip install pillow`). Hace dos cosas críticas de forma determinista:
1. **`masks`:** Convierte la exportación por colores de Revit (`key.png`) en una máscara binaria limpia (`mask.png`), expandiendo 2 px para cubrir bordes sin invadir muros.
2. **`check`:** Compara `plain.png` vs `result.png` **únicamente fuera de la máscara** para verificar numéricamente que la IA no movió ni inventó tabiques.

```python
import json
import os
import sys
from PIL import Image, ImageChops, ImageFilter


def build_mask(plain_path: str, key_path: str, out_dir: str) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    plain = Image.open(plain_path).convert("RGB")
    key = Image.open(key_path).convert("RGB")

    if plain.size != key.size:
        key = key.resize(plain.size, Image.Resampling.NEAREST)

    w, h = key.size
    mask = Image.new("L", (w, h), 0)
    key_px = key.load()
    mask_px = mask.load()

    active_pixels = 0
    for y in range(h):
        for x in range(w):
            r, g, b = key_px[x, y]
            # Detecta zonas de pasillo (verde dominante) o escalera/salida (azul dominante)
            is_corridor = g > 170 and r < 110 and b < 110
            is_stair = b > 170 and r < 110 and g < 110
            if is_corridor or is_stair:
                mask_px[x, y] = 255
                active_pixels += 1

    # Suavizado mínimo de 1 px para evitar dientes de sierra en el borde de máscara
    mask = mask.filter(ImageFilter.MaxFilter(3))
    out_plain = os.path.join(out_dir, "plain.png")
    out_mask = os.path.join(out_dir, "mask.png")
    plain.save(out_plain)
    mask.save(out_mask)

    coverage_pct = round((active_pixels / (w * h)) * 100, 2)
    return {
        "status": "OK",
        "size": [w, h],
        "mask_coverage_pct": coverage_pct,
        "plain_saved": out_plain,
        "mask_saved": out_mask,
    }


def check_wall_fidelity(plain_path: str, result_path: str, mask_path: str, max_drift_pct: float = 2.0) -> dict:
    plain = Image.open(plain_path).convert("L")
    result = Image.open(result_path).convert("L")
    mask = Image.open(mask_path).convert("L")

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
        print("Uso: revit_circulation_masks.py <masks|check> ...")
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "masks" and len(sys.argv) >= 5:
        print(json.dumps(build_mask(sys.argv[2], sys.argv[3], sys.argv[4]), indent=2))
    elif cmd == "check" and len(sys.argv) >= 5:
        print(json.dumps(check_wall_fidelity(sys.argv[2], sys.argv[3], sys.argv[4]), indent=2))
    else:
        print("Argumentos inválidos.")
        sys.exit(1)
```

---

## Ejecución Paso a Paso en un Proyecto Real

1. **Prepara el entorno:** Abre tu modelo `.rvt` en Revit con el servidor `revit-connector` activo y verifica que las habitaciones (`Rooms`) tengan sus nombres correctos (`Pasillo`, `Corridor`, `Vestíbulo`, `Escalera`).
2. **Lanza el comando:** Tanto en **Claude App** como en **Claude Code**, escribe `/revit-circulation-diagram Nivel 01` (sustituyendo por el nombre exacto de tu nivel).
3. **Confirma el envío de imagen:** El agente duplicará la vista, exportará `plain.png` y `key.png`, correrá `revit_circulation_masks.py masks` y te pedirá confirmación antes de enviar la máscara al generador de imagen.
4. **Revisa la auditoría automática:** Al recibir `result.png`, el agente ejecutará `revit_circulation_masks.py check`. Si `outside_drift_pct <= 2.0`, la lámina respeta los muros originales y queda lista para entregar en la carpeta `<modelo>-circ/run-.../`.
