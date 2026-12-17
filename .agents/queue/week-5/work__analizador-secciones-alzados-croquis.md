---
title: "Analizador Crítico de Secciones, Alzados y Croquis Conceptuales"
titleEs: "Analizador Crítico de Secciones, Alzados y Croquis Conceptuales"
titleEn: "Critical Analyzer for Architectural Sections, Elevations, and Concept Sketches"
description: "Herramienta multimodal (**Section Review** + **Elevation Review** + **Sketch Reader**) para extraer compromisos espaciales ocultos en dibujos tempranos."
category: "work"
lang: "es"
date: "2027-01-06"
tags:
  - "Tools"
  - "Secciones"
  - "Alzados"
  - "Croquis"
  - "Multimodal"
status: "published"
featured: false
coverImage: "/graphics/cover-section-sketch-tool.jpg"
---

# Analizador Crítico de Secciones, Alzados y Croquis Conceptuales

Un alzado puede ocultar problemas de profundidad y una sección mal resuelta compromete el paso de instalaciones. Esta herramienta audita croquis, alzados y secciones desde el inicio del proyecto.

## Qué inspecciona
- **Secciones (`Section Review`):** continuidad estructural, plenos de instalaciones y relación real entre cotas.
- **Alzados (`Elevation Review`):** proporción hueco-macizo, ritmos de fachada y elementos no resueltos en esquina.
- **Croquis (`Sketch Reader`):** traducción de intenciones tempranas a compromisos métricos concretos.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Auditor técnico de anteproyecto arquitectónico (Secciones, Alzados y Croquis).
TAREA: Analizar la documentación gráfica adjunta para detectar compromisos espaciales, estructurales y de instalaciones ocultos en fase temprana.

INPUTS:
- Archivo gráfico: [Adjuntar PNG/PDF de sección, alzado o croquis]
- Tipo de dibujo: [Section Review | Elevation Review | Sketch Reader]
- Escala aproximada / cota de referencia conocida: [ej. Altura libre objetivo 3.00 m]
- Sistema constructivo previsto: [ej. Estructura metálica / hormigón armado / madera CLT]

OUTPUTS OBLIGATORIOS (en formato tabla Markdown + resumen ejecutivo):
1. **Continuidad estructural:** Alineación de pilares/muros entre plantas, luces críticas (>7.5 m) y apeos detectados.
2. **Plenos y cotas reales:** Estimación de canto estructural + falso techo MEP; alerta si la altura libre resultante cae por debajo del mínimo normativo.
3. **Alzado y envolvente:** Ratio aproximado hueco-macizo, resolución de encuentros en esquina y coherencia con la sección.
4. **Compromisos métricos:** Lista de 3 decisiones geométricas que deben fijarse antes de pasar a proyecto básico.
```

### 2. Script ejecutable en Python para estudio (`audit_drawings.py`)

```python
#!/usr/bin/env python3
"""Empaqueta planos (secciones/alzados/croquis) y genera un payload de auditoría estructurada."""
import argparse
import base64
import json
from pathlib import Path

def build_audit_payload(image_path: Path, review_mode: str, target_clear_height_m: float) -> dict:
    if not image_path.exists():
        raise FileNotFoundError(f"No se encontró el dibujo: {image_path}")

    encoded_image = base64.b64encode(image_path.read_bytes()).decode("utf-8")
    return {
        "review_mode": review_mode,
        "file_name": image_path.name,
        "constraints": {
            "target_clear_height_m": target_clear_height_m,
            "min_mep_plenum_m": 0.45,
            "check_corner_continuity": True,
        },
        "image_base64_preview": encoded_image[:64] + "...",
        "required_schema": ["structural_continuity", "plenum_clearance", "facade_ratio", "corner_risks"],
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Auditoría temprana de secciones, alzados y croquis.")
    parser.add_argument("image", type=Path, help="Ruta al PNG o JPG del dibujo")
    parser.add_argument("--mode", choices=["section", "elevation", "sketch"], default="section")
    parser.add_argument("--clear-height", type=float, default=3.0, help="Altura libre mínima objetivo (m)")
    args = parser.parse_args()

    payload = build_audit_payload(args.image, args.mode, args.clear_height)
    out_file = args.image.with_suffix(".audit.json")
    out_file.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Payload de auditoría generado en: {out_file}")
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, crisp cutaway architectural section model in matte ceramic and slate-navy #1A1D34 sliced by a frosted periwinkle-blue #7C9CE5 vertical datum plane and tiny amber #EA7A1C pin, zero text. -->
