---
title: "Auditoría de Capas de Control Higrotérmico y Barreras de Aire"
titleEs: "Auditoría de Capas de Control Higrotérmico y Barreras de Aire"
titleEn: "Hygrothermal Control Layers and Air Barrier Continuity Workflow"
description: "Protocolo para trazar la continuidad de las cuatro capas de control (agua, aire, vapor y térmica) alrededor de secciones críticas, petos y juntas."
category: "resource"
lang: "es"
date: "2026-12-16"
tags:
  - "Workflows"
  - "Envolvente"
  - "Higrotérmico"
  - "Detalles"
  - "Sostenibilidad"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-air-barrier-workflow.jpg"
---

# Auditoría de Capas de Control Higrotérmico y Barreras de Aire

La mayoría de patologías de envolvente ocurren en las transiciones: encuentros fachada-cubierta, petos y voladizos. Este flujo combina **Air Barrier Trace**, **Condensation Check** y **Design Parapet**.

## Pasos de inspección en sección
1. Trazar con línea continua la **barrera de agua**, la **barrera de aire**, la **barrera de vapor** y el **aislamiento térmico**.
2. Señalar toda interrupción física en cantos de forjado, anclajes de carpintería y coronaciones de peto.
3. Verificar la posición del punto de rocío respecto a la cara fría del aislante.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (`Air Barrier Trace` + `Condensation Check`)

```text
ROL: Consultor de física de la edificación y control higrotérmico de envolventes.
INPUTS:
- Detalle constructivo en sección (peto, canto de forjado o voladizo) en PDF/imagen.
- Composición de capas de interior a exterior con espesores [mm] y conductividad térmica.
- Zona climática y condiciones interiores de diseño (temperatura [°C] y humedad relativa [%]).

TAREA:
1. Traza la continuidad de las 4 capas de control (agua, aire, vapor, térmica) identificando cualquier discontinuidad física.
2. Evalúa riesgo de condensación intersticial y puentes térmicos en anclajes metálicos o losas pasantes.

OUTPUTS:
- Tabla de discontinuidades: [Zona de encuentro | Capa interrumpida | Riesgo patológico | Solución constructiva].
- Checklist de corrección previo a planos de detalle 1:10.
```

### 2. Definición `SKILL.md` lista para estudio (`hygrothermal-audit`)

```markdown
---
name: hygrothermal-audit
description: Audita la continuidad de barreras de agua, aire, vapor y aislamiento térmico en detalles de envolvente.
---
# Protocolo de Auditoría Higrotérmica

1. **Lectura de sección:** identificar el orden de capas de interior a exterior y localizar elementos estructurales pasantes.
2. **Trazado de las 4 líneas de control:**
   - Agua (WRB): verificar solapes a favor de gravedad y evacuación en vierteaguas.
   - Aire: confirmar sellado continuo en juntas carpintería-muro y coronación de peto.
   - Vapor: comprobar ubicación respecto a la zona climática (cara caliente del aislante).
   - Térmica: señalar roturas de puente térmico en cantos de forjado y ménsulas.
3. **Salida obligatoria:** emitir informe con severidad (CRÍTICO / MODERADO / OK) y detalle de remediación.
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, layered cutaway architectural wall-to-roof parapet section in ceramic and slate-navy #1A1D34 with a continuous frosted emerald-green #6EE7B7 control layer and tiny amber #EA7A1C thermal bridge pin, zero text. -->
