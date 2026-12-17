---
title: "Detector de Cambios No Declarados entre Revisiones de Planos y Memorias"
titleEs: "Detector de Cambios No Declarados entre Revisiones de Planos y Memorias"
titleEn: "Undeclared Revision Diff Detector for Architectural Drawings and Specs"
description: "Utilidad de comparación estructurada (**Drawing Diff** + **Document Diff**) para localizar diferencias dimensionales o de texto entre emisiones consecutivas."
category: "work"
lang: "es"
date: "2026-12-30"
tags:
  - "Tools"
  - "Drawing Diff"
  - "Coordinación"
  - "QA"
  - "Documentación"
status: "published"
featured: false
coverImage: "/graphics/cover-revision-diff-tool.jpg"
---

# Detector de Cambios entre Revisiones de Planos y Memorias

En entregas iterativas, los cambios omitidos en las nubes de revisión generan sobrecostes en obra. Este sistema cruza dos versiones consecutivas de planos o pliegos (**Drawing Diff** + **Document Diff**) para listar cada alteración efectiva.

## Salida estructurada
- Elementos añadidos, eliminados o desplazados entre la emisión A y la emisión B.
- Modificaciones de texto en especificaciones que alteran calidades, tolerancias o alcance contractual.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (`Drawing Diff` + `Document Diff`)

```text
ROL: Coordinador de documentación técnica y control de revisiones de proyecto.
INPUTS:
- Emisión A (versión base) y Emisión B (nueva versión) de planos en PDF o memoria técnica en TXT/Markdown.
- Registro oficial de nubes de revisión declaradas por el equipo.

TAREA:
1. Compara ambas emisiones identificando diferencias de cotas, textos de especificaciones, espesores o elementos suprimidos/añadidos.
2. Cruza los cambios detectados contra las nubes de revisión declaradas para aislar cambios NO declarados.

OUTPUTS:
- Tabla de discrepancias: [Ubicación/Sección | Emisión A | Emisión B | ¿Declarado en Nube? (SÍ/NO) | Impacto en Obra].
- Alerta prioritaria de cambios con impacto en mediciones o presupuesto.
```

### 2. Script ejecutable en Python (`spec_diff_detector.py`)

```python
import difflib
import json
from pathlib import Path

def detect_spec_changes(file_a: str, file_b: str) -> dict:
    lines_a = Path(file_a).read_text(encoding="utf-8").splitlines()
    lines_b = Path(file_b).read_text(encoding="utf-8").splitlines()
    diff = list(difflib.unified_diff(lines_a, lines_b, fromfile=file_a, tofile=file_b, lineterm=""))
    added = [l[1:] for l in diff if l.startswith("+") and not l.startswith("+++")]
    removed = [l[1:] for l in diff if l.startswith("-") and not l.startswith("---")]
    return {
        "added_count": len(added),
        "removed_count": len(removed),
        "added_preview": added[:10],
        "removed_preview": removed[:10],
    }

if __name__ == "__main__":
    print(json.dumps(detect_spec_changes("memoria_revA.txt", "memoria_revB.txt"), indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, two overlapping matte ceramic and slate-navy #1A1D34 drawing plates offset slightly to reveal a frosted periwinkle-blue #7C9CE5 delta strip and tiny amber #EA7A1C alignment pin, zero text. -->
