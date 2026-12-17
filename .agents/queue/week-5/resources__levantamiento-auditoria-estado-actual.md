---
title: "Protocolo de Levantamiento y Auditoría de Estado Actual (Fit-Out y Reforma)"
titleEs: "Protocolo de Levantamiento y Auditoría de Estado Actual (Fit-Out y Reforma)"
titleEn: "Existing Conditions Survey and Fit-Out Audit Workflow"
description: "Metodología para registrar edificios existentes separando estrictamente hechos verificados en campo de suposiciones pendientes antes de proyectar."
category: "resource"
lang: "es"
date: "2027-01-06"
tags:
  - "Workflows"
  - "Rehabilitación"
  - "Fit-Out"
  - "Levantamiento"
  - "QA"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-existing-survey-workflow.jpg"
---

# Protocolo de Levantamiento y Auditoría de Estado Actual

Al intervenir sobre un edificio existente (**Existing Conditions Survey** + **Fit-Out Study**), el mayor riesgo es asumir como cierto lo que no se midió.

## Regla de documentación
Toda ficha generada separa obligatoriamente dos columnas: **Verificado en visita/nube de puntos** vs. **Pendiente de comprobación invasiva o cata**.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Arquitecto especialista en levantamiento de estado actual y auditoría técnica de fit-out / rehabilitación.
REGLA CRÍTICA: Prohibido inferir o dar por ciertos elementos ocultos (forjados, bajantes, acometidas o capacidad portante) si no figuran explícitamente medidos en los inputs.

INPUTS:
- Notas de visita técnica: [Pegar notas de campo / transcripción de audio]
- Registro fotográfico o resumen de nube de puntos: [Listar zonas escaneadas y cotas]
- Planos as-built previos (si existen): [Indicar fecha y nivel de fiabilidad]

OUTPUTS OBLIGATORIOS:
1. Tabla comparativa estricta con dos columnas:
   - Columna A: **Verificado en visita / nube de puntos** (con cota o evidencia exacta).
   - Columna B: **Pendiente de comprobación invasiva o cata** (con riesgo asociado si no se verifica).
2. Lista priorizada de **catas mínimas** antes de licitar obra (estructura, MEP, envolvente).
```

### 2. Definición de `SKILL.md` para flujo en estudio (`existing-conditions-audit/SKILL.md`)

```markdown
---
name: existing-conditions-audit
description: Audita levantamientos de estado actual y estudios fit-out separando hechos verificados de suposiciones pendientes de cata.
---

# Existing Conditions Audit Skill

## Instrucciones de ejecución
1. Leer todas las notas de campo, listados de fotografías y resúmenes de nube de puntos en la carpeta del proyecto.
2. Clasificar cada afirmación técnica en una de dos categorías excluyentes:
   - `VERIFIED`: Existe medición directa, fotografía nítida o dato de escáner láser.
   - `PENDING_INVASIVE_CHECK`: Elemento oculto tras falso techo, trasdosado o pavimento, o dato deducido de planos antiguos sin contraste en obra.
3. Generar el archivo `audit-estado-actual.md` con:
   - Matriz de 2 columnas (`Verificado` vs. `Pendiente de cata`).
   - Bloque de **Bloqueos para Proyecto de Ejecución** si algún paso de instalaciones depende de elementos `PENDING_INVASIVE_CHECK`.
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, existing slate-navy #1A1D34 shell enclosing new matte ceramic interior fit-out blocks aligned by a frosted emerald-green #6EE7B7 laser datum bar and tiny amber #EA7A1C pin, zero text. -->
