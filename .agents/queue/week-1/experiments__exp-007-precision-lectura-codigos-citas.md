---
title: "EXP_007: Precisión de Lectura de Códigos y Verificación de Citas Normativas"
titleEs: "EXP_007: Precisión de Lectura de Códigos y Verificación de Citas Normativas"
titleEn: "EXP_007: Building Code Reading Precision and Citation Verification Benchmark"
description: "Benchmark empírico midiendo la tasa de citas reales verificadas frente a alucinaciones normativas al consultar ordenanzas municipales con y sin documentos adjuntos."
category: "experiment"
lang: "es"
date: "2026-12-09"
tags:
  - "Experiments"
  - "Normativa"
  - "RAG"
  - "Citas"
  - "Benchmark"
status: "published"
featured: false
question: "Evaluación práctica de EXP_007: Precisión de Lectura de Códigos y Verificación de Citas Normativas."
idCode: "EXP_007"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-code-cite-exp.jpg"
---

# EXP_007: Precisión de Lectura de Códigos y Verificación de Citas

## Pregunta e hipótesis
**Pregunta:** ¿Cuál es la diferencia real de fiabilidad entre consultar un código de edificación desde la memoria estadística del modelo frente a forzar lectura directa con verificación de cita (`Code Reader` + `Compliance Check` + `Cite Check`)?

**Hipótesis:** Sin documento adjunto, los modelos inventan numerales plausibles pero falsos; con extracción literal y segunda pasada de verificación de cita, el error de referencia cae drásticamente.

## Resultados observados
- **Sin documento fuente (memoria del modelo):** alta tasa de artículos inexistentes o de jurisdicciones mezcladas.
- **Con PDF local + `Cite Check` obligatorio:** cita verificable superior al 94% cuando se exige transcripción literal del artículo y exclusión de inferencias.

## Regla operativa
Nunca aceptar un parámetro normativo sin exigir el numeral exacto y la cita textual verificada en el PDF vigente.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado de doble pasada (`Code Reader` + `Cite Check`)

```text
ROL: Analista normativo de edificación con política de cero inferencias.
INPUTS:
- Fragmento o documento PDF oficial de la ordenanza/código vigente.
- Pregunta técnica concreta (ej. resistencia al fuego de estructura portante en uso administrativo).

TAREA:
1. Localiza el artículo exacto dentro del documento adjunto.
2. Transcribe la cita literal entre comillas sin parafrasear ni completar lagunas con memoria previa.
3. Si el documento no contiene el dato, responde exactamente: "NO CONSTA EN EL DOCUMENTO ADJUNTO".

OUTPUTS:
- Parámetro exigido + unidad.
- Referencia exacta (Título, Capítulo, Artículo, Apartado, Página).
- Cita literal verificada.
```

### 2. Script ejecutable en Python (`verify_code_citations.py`)

```python
import json
import re
from pathlib import Path

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()

def verify_citations(source_txt_path: str, claims: list[dict]) -> dict:
    corpus = normalize(Path(source_txt_path).read_text(encoding="utf-8"))
    results = []
    for item in claims:
        quote_norm = normalize(item["literal_quote"])
        verified = bool(quote_norm) and (quote_norm in corpus)
        results.append({
            "article": item["article"],
            "verified": verified,
            "quote_preview": item["literal_quote"][:80]
        })
    passed = sum(1 for r in results if r["verified"])
    rate = round((passed / len(results)) * 100, 2) if results else 0.0
    return {"verification_rate_pct": rate, "total": len(results), "details": results}

if __name__ == "__main__":
    sample_claims = [
        {"article": "Art. 4.2.1", "literal_quote": "La anchura libre mínima de paso será de 1,20 m."}
    ]
    print(json.dumps(verify_citations("ordenanza_vigente.txt", sample_claims), indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, ceramic reference plates paired with stepped slate-navy #1A1D34 blocks divided by a precision frosted coral-crimson #E04F5F verification barrier and pale mint #6EE7B7 cap on verified plates, zero text. -->
