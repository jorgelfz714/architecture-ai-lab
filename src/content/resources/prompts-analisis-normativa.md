---
title: "Guía de Prompts Estructurados para Interpretación de Normativa Urbanística"
titleEs: "Guía de Prompts Estructurados para Interpretación de Normativa Urbanística"
titleEn: "Structured Prompt Guide for Urban Zoning Code Interpretation"
description: "Plantillas de prompting con esquemas JSON para auditar memorias técnicas frente a ordenanzas municipales."
category: "resource"
date: "2026-09-18"
tags:
  - "Prompts"
  - "Normativa"
  - "Workflow"
topics:
  - "Codes & Audits"
  - "Site & Urban"
status: "published"
featured: true
resourceType: "Prompt Guide"
downloads: 121
coverImage: "/graphics/cover-normativa-protocol.jpg"
---

# Guía de Prompts Estructurados para Interpretación de Normativa Urbanística

Esta guía proporciona directrices para consultar códigos de edificación locales minimizando alucinaciones mediante la técnica *Few-Shot Chain of Thought* y respuestas forzadas en JSON.

## Estructura del Prompt Base

```text
Actúa como revisor técnico urbanístico. Analiza el siguiente extracto de la normativa de edificación respecto a la parcela propuesta:

[INSERTAR NORMA: Parámetros urbanísticos - Retiros, Altura Máxima, Ocupación]

Revisa el siguiente proyecto preliminar:
- Altura propuesta: [X] m
- Retiro frontal: [Y] m
- Coeficiente de ocupación: [Z] %

Genera un informe con los siguientes campos:
1. "cumplimiento": booleano
2. "articulo_afectado": número de artículo
3. "observacion_tecnica": justificación sin inferencias no citadas
```

## Reglas de Validación
1. No aceptar suposiciones si un dato dimensional no se especifica en la memoria.
2. Citar textualmente el numeral de la ordenanza aplicable.

---

## Kit de Implementación en Proyecto Real

### 1. Script Python de Extracción y Validación Normativa (`check_zoning_json.py`)

Para evitar respuestas ambiguas del modelo, valida automáticamente la salida JSON del LLM y genera un semáforo de cumplimiento (`PASS` / `FAIL` / `VERIFY`) antes de incorporarlo a la memoria:

```python
import json
import sys

def validate_zoning_report(report_json_path: str) -> None:
    with open(report_json_path, encoding="utf-8") as f:
        items = json.load(f)

    if isinstance(items, dict):
        items = [items]

    for idx, item in enumerate(items, 1):
        art = item.get("articulo_afectado", "SIN_ARTICULO")
        ok = item.get("cumplimiento")
        obs = item.get("observacion_tecnica", "").strip()
        if not art or art == "SIN_ARTICULO":
            status = "VERIFY (falta cita textual)"
        elif ok is True:
            status = "PASS"
        else:
            status = "FAIL"
        print(f"[{idx}] {status} | Art.: {art} -> {obs}")

if __name__ == "__main__":
    validate_zoning_report(sys.argv[1])
```

### 2. Conexión con PDFs Reales (Skill / Claude / Antigravity)

1. Convierte la ordenanza municipal (PDF) a texto limpio o adjúntala directamente como contexto junto con la ficha urbanística de la parcela.
2. Ejecuta el prompt base forzando salida JSON pura (sin texto adicional).
3. Guarda la respuesta en `zoning_audit.json` y corre `python check_zoning_json.py zoning_audit.json` para auditar que **ningún artículo quede sin cita textual**.
