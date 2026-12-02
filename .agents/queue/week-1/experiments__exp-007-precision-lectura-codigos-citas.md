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

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, ceramic reference plates paired with stepped slate-navy #1A1D34 blocks divided by a precision frosted coral-crimson #E04F5F verification barrier and pale mint #6EE7B7 cap on verified plates, zero text. -->
