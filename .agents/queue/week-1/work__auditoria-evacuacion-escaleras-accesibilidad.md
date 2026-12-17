---
title: "Auditoría Normativa de Evacuación, Escaleras y Accesibilidad"
titleEs: "Auditoría Normativa de Evacuación, Escaleras y Accesibilidad"
titleEn: "Code Audit for Egress, Stair Geometry, and Accessibility Clearances"
description: "Herramienta analítica para verificar conteo de salidas, distancias máximas de recorrido, geometría de escaleras y radios de giro accesibles antes de emitir planos."
category: "work"
lang: "es"
date: "2026-12-09"
tags:
  - "Tools"
  - "Evacuación"
  - "Accesibilidad"
  - "Normativa"
  - "Seguridad de Vida"
status: "published"
featured: false
coverImage: "/graphics/cover-egress-stair-tool.jpg"
---

# Auditoría Normativa de Evacuación, Escaleras y Accesibilidad

Los errores de seguridad de vida y accesibilidad suelen detectarse tarde, cuando las revisiones municipales exigen redibujar núcleos verticales completos. Esta utilidad integra tres comprobaciones deterministas (**Design Egress**, **Design Stair** y **Design Accessible Restroom**) sobre plantas preliminares.

## Qué verifica automáticamente
1. **Recorridos y salidas (`Design Egress`):** número mínimo de salidas independientes por aforo, separación angular entre puertas y distancia máxima real medida por eje de paso (no en línea recta).
2. **Geometría de escaleras (`Design Stair`):** relación huella-contrahuella, anchura libre útil entre pasamanos, rellanos intermedios y altura libre de paso bajo losa.
3. **Solapamiento de giros accesibles (`Design Accessible Restroom`):** comprobación física de que los círculos de giro de 1,50 m, barridos de puerta y transferencias laterales no colisionan con aparatos sanitarios.

## Criterio de uso en estudio
Exporta la planta acotada de cada núcleo, adjunta los parámetros mínimos de la ordenanza local y utiliza el reporte como lista de bloqueo previa a la coordinación estructural.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (Auditoría de Evacuación, Escaleras y Accesibilidad)

```text
ROL: Auditor técnico de seguridad de vida y accesibilidad arquitectónica.
INPUTS:
- Planta acotada del núcleo (PDF/imagen o tabla de dimensiones).
- Aforo por planta [personas] y uso principal del edificio.
- Límites normativos locales: recorrido máximo [m], ancho mínimo de escalera [m], rango huella/contrahuella [cm], diámetro de giro accesible [1.50 m].

TAREA:
1. Design Egress: verifica número de salidas independientes, separación angular mínima y recorrido real por eje de paso hasta salida de planta.
2. Design Stair: comprueba relación 2C + H (Blondel), ancho libre entre pasamanos, fondo de rellanos y altura libre de paso.
3. Design Accessible Restroom: verifica que el círculo de Ø 1.50 m y los barridos de puerta no invaden aparatos sanitarios ni áreas de transferencia lateral.

OUTPUTS:
- Tabla Markdown: [Elemento | Medida Proyecto | Límite Normativo | Estado (OK/BLOQUEO) | Acción Correctiva].
- Lista priorizada de bloqueos críticos antes de emitir planos a estructura.
```

### 2. Script ejecutable en Python (`audit_egress_stair.py`)

```python
import json
from dataclasses import dataclass, asdict

@dataclass
class CoreAuditInput:
    occupant_load: int
    exits_count: int
    max_travel_m: float
    limit_travel_m: float
    riser_cm: float
    tread_cm: float
    stair_width_m: float
    min_stair_width_m: float
    turning_circle_m: float = 1.50

def run_audit(data: CoreAuditInput) -> dict:
    blondel = 2 * data.riser_cm + data.tread_cm
    checks = {
        "egress_exits_ok": data.exits_count >= (2 if data.occupant_load > 50 else 1),
        "egress_travel_ok": data.max_travel_m <= data.limit_travel_m,
        "stair_blondel_cm": round(blondel, 2),
        "stair_blondel_ok": 60.0 <= blondel <= 65.0,
        "stair_width_ok": data.stair_width_m >= data.min_stair_width_m,
        "accessible_turning_ok": data.turning_circle_m >= 1.50,
    }
    checks["blocking_issues"] = [k for k, v in checks.items() if k.endswith("_ok") and not v]
    return {"input": asdict(data), "results": checks}

if __name__ == "__main__":
    sample = CoreAuditInput(
        occupant_load=120, exits_count=2, max_travel_m=24.5, limit_travel_m=25.0,
        riser_cm=17.5, tread_cm=28.0, stair_width_m=1.20, min_stair_width_m=1.10,
        turning_circle_m=1.50
    )
    print(json.dumps(run_audit(sample), indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, matte off-white ceramic architectural stair flight and egress corridor model over slate-navy #1A1D34 baseplate, frosted periwinkle-blue #7C9CE5 egress path strip and tiny matte amber #EA7A1C pin at exit threshold, zero text. -->
