---
title: "EXP_014: Límite del Detalle Interior y Carpintería a Medida con IA"
titleEs: "EXP_014: Límite del Detalle Interior y Carpintería a Medida con IA"
titleEn: "EXP_014: Limits of AI in Interior Detailing, Partitions, and Custom Millwork"
description: "Evaluación de capacidades y límites tectónicos de los agentes al asistir en diseño interior, particiones técnicas y despiece de carpintería fija."
category: "experiment"
lang: "es"
date: "2027-01-27"
tags:
  - "Experiments"
  - "Interiores"
  - "Carpintería"
  - "Tectónica"
  - "Benchmark"
status: "published"
featured: false
question: "Evaluación práctica de EXP_014: Límite del Detalle Interior y Carpintería a Medida con IA."
idCode: "EXP_014"
readingTime: "8 min read"
peerReviewed: true
coverImage: "/graphics/cover-interior-millwork-exp.jpg"
---

# EXP_014: Límite del Detalle Interior y Carpintería a Medida

## Pregunta
¿Dónde aporta valor real la IA en detalle interior (**Design Interior**, **Design Millwork**, **Design Partition**) y dónde falla la lógica constructiva?

## Conclusión
Excelente para generar listas de verificación de herrajes, encuentros con zócalos y secuencia de montaje en taller; insuficiente para resolver por sí sola fijaciones ocultas, tolerancias de obra y comportamiento táctil de materiales reales.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Asistente de diseño interior y carpintería fija (Design Interior / Millwork / Partition).
LÍMITE EXPLÍCITO: La IA asiste en despiece y checklist de taller, pero NO sustituye la definición de anclajes ocultos ni tolerancias de obra.

INPUTS:
- Tipo de elemento: [Panelado acústico | Mueble fijo | Mampara técnica]
- Dimensiones generales y materialidad: [ej. Tablero chapado roble 19 mm sobre rastrelado]
- Soporte existente y condiciones ambientales: [ej. Placa yeso laminado, zona húmeda / alto tránsito]

OUTPUTS OBLIGATORIOS:
1. Lista de verificación de herrajes, cantos, zócalos y secuencia lógica de montaje en taller.
2. Bloque de **Validación Tectónica Manual Obligatoria**: fijaciones ocultas, holguras de dilatación, encuentros con paramentos desplomados y aprobación física de muestra.
```

### 2. Archivo `SKILL.md` de control tectónico (`millwork-tectonic-guard/SKILL.md`)

```markdown
---
name: millwork-tectonic-guard
description: Genera checklists de fabricación y montaje para carpintería fija y particiones interiores imponiendo revisión manual de fijaciones y tolerancias.
---

# Millwork & Interior Detailing Guard Skill

## Flujo de trabajo
1. Generar el despiece de componentes visibles, herrajes estándar y secuencia de instalación en obra.
2. Añadir obligatoriamente la sección `PENDIENTE_DE_DETALLE_CONSTRUCTIVO` señalando:
   - Capacidad portante del trasdosado o soporte para fijaciones ocultas.
   - Tolerancia de ajuste en obra (mínimo 10–15 mm en entregas contra muros existentes).
   - Verificación física de muestra real de acabado bajo la iluminación definitiva del proyecto.
```

<!-- TARGET_COLLECTION: experiments -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, precision-milled custom ceramic and slate-navy #1A1D34 joinery assembly showing pale mint #6EE7B7 mounting tolerances and coral-crimson #E04F5F structural anchor limit pin, zero text. -->
