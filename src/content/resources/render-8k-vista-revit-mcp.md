---
title: "Render 8K Revit"
titleEs: "Render 8K Revit"
titleEn: "8K Revit Render"
description: "Renderiza una vista 3D de Revit respetando cámara, geometría y materiales, y la reescala a 8K (~10,000 px) con comparación de recortes al 100%."
category: "resource"
lang: "es"
date: "2026-12-17"
tags:
  - "Workflows"
  - "Revit"
  - "MCP"
  - "Renders"
  - "8K"
topics:
  - "Renders & Visual"
  - "BIM & MCP"
status: "published"
featured: false
resourceType: "Skill & MCP Workflow"
downloads: 168
coverImage: "/graphics/cover-revit-8k-render.jpg"
---

# Render 8K Revit

Generar un render arquitectónico en alta resolución directamente desde Revit suele obligar a elegir entre velocidad (2K rápidos pero borrosos al hacer zoom) o pipelines pesados en motores externos. Si se pide a una IA que reescale sin control, suele deformar carpinterías, junturas o texturas respecto a la vista original.

Este workflow implementa el Skill **`/revit-8k-render`** en modo dual (**Claude App** y **Claude Code**) conectando Revit vía **MCP** con una pasada base a 2K, un escalado controlado a **8K (~10,000 px en el lado mayor)** y un script Python (`revit_8k_qa.py`) que extrae **dos recortes al 100%** (detalle + arista) y verifica numéricamente la fidelidad geométrica.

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

2. **Carga el Skill** en `Customize > Plugins / Skills` adjuntando `.claude/skills/revit-8k-render/` y reinicia Claude App.
3. En cualquier chat con tu modelo de Revit abierto, escribe:

```text
/revit-8k-render Vista 3D Acceso Principal
```

### Modo 2 — Claude Code (Terminal / IDE)

1. Crea la estructura del Skill en `.claude/skills/revit-8k-render/`:

```text
.claude/skills/revit-8k-render/
├── SKILL.md
└── scripts/
    └── revit_8k_qa.py
```

2. Reinicia tu sesión (`claude`) y ejecuta:

```text
/revit-8k-render Vista 3D Acceso Principal
```

---

## Especificación del Archivo `SKILL.md`

Guarda este contenido en `.claude/skills/revit-8k-render/SKILL.md`:

```markdown
---
name: revit-8k-render
description: Renderiza una vista 3D de Revit a 2K manteniendo cámara y materiales, la reescala a 8K (~10,000 px) y compara recortes al 100%.
---

# Render 8K desde Revit (/revit-8k-render)

## Pre-requisitos de herramientas
Requiere un conector MCP de Revit (`revit-connector`) y una herramienta/MCP de generación y reescalado de imagen.
Si falta cualquiera de los dos conectores, indica qué servidor MCP falta conectar y detén la ejecución.

## Pasos (`Steps`)
1. Duplica la vista 3D indicada por el usuario y expórtala a ~2000 px de ancho (`view_2k_input.png`).
2. Envía `view_2k_input.png` al modelo de imagen pidiendo un render fotorrealista que mantenga exactamente la cámara, cada objeto arquitectónico y los materiales de Revit (`render_2k.png`).
3. Reeescala `render_2k.png` a **8K (~10,000 px en el lado mayor)** pidiendo mantener la imagen exactamente igual y añadir únicamente nitidez y microdetalle material (`render_8k.png`).
4. Ejecuta `python scripts/revit_8k_qa.py crops render_2k.png render_8k.png <carpeta_salida>` para extraer dos recortes comparativos al 100% (un detalle de material y una arista estructural) junto con la métrica de fidelidad geométrica.
5. Muestra al usuario la imagen completa, ambos recortes comparativos (2K vs 8K) y los números de preservación de líneas. Si se movieron aristas o se inventaron elementos, infórmalo y ofrece una nueva pasada.

## Reglas de seguridad (`Rules`)
- Trabaja SIEMPRE sobre copias de vistas; nunca modifiques la vista original ni guardes el modelo `.rvt`.
- Antes de enviar imágenes al generador externo, indica qué archivos se enviarán y espera confirmación explícita.
- Guarda cada exportación, resultado 2K, resultado 8K, recortes y prompt en `<nombre-modelo>-8k/run-<YYYYMMDD-HHMM>/` junto al archivo del modelo.
- Detén el proceso tras 10 minutos o 2 intentos fallidos e informa al usuario exactamente qué ocurrió.
```

---

## Script Completo: Recortes al 100% y Auditoría de Fidelidad (`revit_8k_qa.py`)

Guarda este script en `.claude/skills/revit-8k-render/scripts/revit_8k_qa.py` (requiere `Pillow`: `pip install pillow`). Compara la pasada base (`render_2k.png`) frente al resultado 8K (`render_8k.png`), genera dos recortes al 100% (`crop_detail_2k_vs_8k.png` y `crop_edge_2k_vs_8k.png`) y calcula la deriva estructural para evitar geometría inventada:

```python
import json
import os
import sys
from PIL import Image, ImageChops


def make_comparison_crops(render_2k_path: str, render_8k_path: str, out_dir: str, crop_size: int = 400, max_mae: float = 18.0) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    im2k = Image.open(render_2k_path).convert("RGB")
    im8k = Image.open(render_8k_path).convert("RGB")

    w2, h2 = im2k.size
    w8, h8 = im8k.size

    # Reescalar 8K al tamaño 2K para medir fidelidad geométrica sin inventos
    im8k_down = im8k.resize((w2, h2), Image.Resampling.LANCZOS)
    diff = ImageChops.difference(im2k.convert("L"), im8k_down.convert("L"))
    hist = diff.histogram()
    total_px = w2 * h2
    mae = round(sum(i * hist[i] for i in range(256)) / total_px, 2) if total_px > 0 else 0.0

    # Extraer dos recortes al 100% del 8K (detalle central + arista superior-izquierda)
    cw = min(crop_size, w8, w2)
    ch = min(crop_size, h8, h2)
    scale_x = w8 / w2 if w2 > 0 else 1.0
    scale_y = h8 / h2 if h2 > 0 else 1.0

    specs = {
        "detail": (int(w8 * 0.5 - cw / 2), int(h8 * 0.5 - ch / 2)),
        "edge": (int(w8 * 0.15), int(h8 * 0.15)),
    }

    saved = {}
    for name, (x8, y8) in specs.items():
        x8 = max(0, min(w8 - cw, x8))
        y8 = max(0, min(h8 - ch, y8))
        crop8 = im8k.crop((x8, y8, x8 + cw, y8 + ch))

        x2 = max(0, min(w2 - cw, int(x8 / scale_x)))
        y2 = max(0, min(h2 - ch, int(y8 / scale_y)))
        crop2 = im2k.crop((x2, y2, x2 + cw, y2 + ch))

        side_by_side = Image.new("RGB", (cw * 2, ch))
        side_by_side.paste(crop2, (0, 0))
        side_by_side.paste(crop8, (cw, 0))
        out_path = os.path.join(out_dir, f"crop_{name}_2k_vs_8k.png")
        side_by_side.save(out_path)
        saved[name] = out_path

    return {
        "status": "OK",
        "size_2k": [w2, h2],
        "size_8k": [w8, h8],
        "mean_abs_diff": mae,
        "max_allowed_mae": max_mae,
        "verdict": "PASS" if mae <= max_mae else "RETRY_RECOMMENDED",
        "crops_saved": saved,
    }


if __name__ == "__main__":
    if len(sys.argv) < 5 or sys.argv[1] != "crops":
        print("Uso: revit_8k_qa.py crops <render_2k.png> <render_8k.png> <out_dir>")
        sys.exit(1)
    print(json.dumps(make_comparison_crops(sys.argv[2], sys.argv[3], sys.argv[4]), indent=2))
```

---

## Ejecución Paso a Paso en un Proyecto Real

1. **Selecciona tu vista 3D en Revit:** Activa la vista con cámara bloqueada y asegúrate de tener conectado `revit-connector`.
2. **Ejecuta `/revit-8k-render <Vista>`:** El agente duplicará la vista y exportará la imagen base a ~2000 px.
3. **Confirma las dos pasadas (2K + 8K):** Aprueba primero la pasada de render 2K y luego el reescalado a 8K (~10,000 px) tras validar cámara y materiales.
4. **Inspecciona los recortes al 100%:** El agente correrá `revit_8k_qa.py crops` y te mostrará `crop_detail_2k_vs_8k.png`, `crop_edge_2k_vs_8k.png` y el veredicto (`PASS` si `mean_abs_diff <= 18.0`).
