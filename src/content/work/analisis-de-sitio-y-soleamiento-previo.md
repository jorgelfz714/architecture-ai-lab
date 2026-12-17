---
title: "Sistema de Análisis de Sitio, Soleamiento y Condicionantes Previos al Trazado"
titleEs: "Sistema de Análisis de Sitio, Soleamiento y Condicionantes Previos al Trazado"
titleEn: "Site Analysis, Solar Shadow, and Pre-Design Constraints System"
description: "Utilidad computacional para leer topografía, trayectorias solares, alcance de sombras y ganancia de luz natural antes de dibujar la primera línea del proyecto."
category: "work"
lang: "es"
date: "2026-12-02"
tags:
  - "Tools"
  - "Site Analysis"
  - "Soleamiento"
  - "Sostenibilidad"
  - "Topografía"
topics:
  - "Site & Urban"
status: "published"
featured: true
downloads: 142
coverImage: "/graphics/cover-site-analysis-tool.jpg"
---

# Sistema de Análisis de Sitio, Soleamiento y Condicionantes Previos al Trazado

Gran parte de los errores ambientales y de implantación ocurren antes de abrir el software de modelado, cuando se interpreta el emplazamiento como un polígono plano y neutro.

Este sistema reúne tres herramientas analíticas previas al diseño —**Site Analysis**, **Shadow Study** y **Daylight Study**— orientadas a extraer qué decisiones impone el lugar desde el primer día.

---

## Componentes del análisis previo

### 1. Lectura de condicionantes de sitio (`Site Analysis`)
Estructura el diagnóstico físico y urbano de la parcela antes de proponer volumetría:
- **Topografía y escorrentía:** pendientes dominantes, cotas de acceso obligadas y puntos naturales de drenaje.
- **Bordes y medianeras:** alturas de edificaciones colindantes, servidumbres visuales, frentes ruidosos y jerarquía viaria.
- **Vientos dominantes y microclima:** exposición a brisas favorables frente a fachadas sometidas a sobrecalentamiento o rachas extremas.

### 2. Cálculo solar y alcance de sombras (`Shadow Study`)
Modela el comportamiento geométrico del sol para la latitud exacta de la parcela en **solsticio de verano, solsticio de invierno y equinoccios**:
- Evalúa qué franjas del entorno proyectan sombra sobre el solar en horas críticas.
- Determina la envolvente de impacto de sombra propia sobre espacios públicos o parcelas vecinas.

### 3. Profundidad de iluminación natural (`Daylight Study`)
Calcula hasta dónde penetra útilmente la luz natural en función de la altura libre de planta y la proporción de huecos:
- Señala qué zonas interiores quedan por debajo de los umbrales de confort lumínico sin apoyo artificial.
- Orienta la ubicación óptima de patios, lucernarios o núcleos de servicio en la zona profunda de la planta.

---

## Criterio de uso en el laboratorio

Estas herramientas no sustituyen el trabajo de campo ni las simulaciones energéticas certificadas en motores deterministas (como Ladybug Tools o EnergyPlus), pero permiten **establecer hipótesis de implantación sólidas en minutos** y descartar volumetrías inviables desde la etapa de anteproyecto.

---

## Kit de Implementación con IA (Proyecto Real)

### 1. Script Determinista de Geometría Solar y Sombras (`solar_shadow_audit.py`)

En lugar de pedirle a un LLM que "adivine" ángulos solares, ejecuta este script ligero (sin dependencias externas) para calcular elevación solar, azimut aproximado y longitud real de sombra (`L = H / tan(elev)`) para la latitud de tu parcela:

```python
import json
import math
import sys
from datetime import datetime

def solar_position(lat_deg: float, day_of_year: int, solar_hour: float) -> dict:
    lat = math.radians(lat_deg)
    decl = math.radians(23.44 * math.sin(math.radians((360 / 365) * (day_of_year - 81))))
    hour_angle = math.radians(15.0 * (solar_hour - 12.0))
    sin_elev = math.sin(lat) * math.sin(decl) + math.cos(lat) * math.cos(decl) * math.cos(hour_angle)
    elev = math.asin(max(-1.0, min(1.0, sin_elev)))
    elev_deg = math.degrees(elev)
    return {
        "solar_hour": solar_hour,
        "elevation_deg": round(elev_deg, 2),
        "shadow_factor_H": round(1.0 / math.tan(elev), 2) if elev_deg > 2.0 else "N/A (rasante)",
    }

def run_site_solar(lat_deg: float, building_height_m: float) -> dict:
    dates = {"solsticio_verano": 172, "equinoccio": 80, "solsticio_invierno": 355}
    hours = [9.0, 12.0, 15.0]
    results = {}
    for label, doy in dates.items():
        results[label] = []
        for h in hours:
            pos = solar_position(lat_deg, doy, h)
            factor = pos["shadow_factor_H"]
            pos["shadow_length_m"] = round(factor * building_height_m, 2) if isinstance(factor, float) else factor
            results[label].append(pos)
    return {"lat_deg": lat_deg, "height_m": building_height_m, "studies": results}

if __name__ == "__main__":
    lat = float(sys.argv[1])      # Ej: 40.4168 (Madrid) o -12.0464 (Lima)
    height = float(sys.argv[2])   # Altura máxima en metros, ej: 15.0
    print(json.dumps(run_site_solar(lat, height), indent=2, ensure_ascii=False))
```

### 2. Prompt de Diagnóstico de Sitio y Profundidad Lumínica

Pasa la salida JSON del script anterior junto con una captura aérea o plano catastral de la parcela y ejecuta este prompt:

```text
Actúa como arquitecto especialista en implantación bioclimática. Con los datos solares reales adjuntos (JSON) y el plano/foto del emplazamiento:

1. Identifica qué fachadas y espacios exteriores quedan en sombra crítica a las 09:00 y 15:00 en solsticio de invierno.
2. Evalúa el alcance de sombra proyectada sobre colindantes (shadow_length_m) frente a los anchos de calle o patios existentes.
3. Aplica la regla preliminar de profundidad de luz natural (2.0x a 2.5x la altura libre de ventana) para señalar qué crujías requerirán patio interior o lucernario.

Entrega una tabla de condicionantes de partida (Topografía, Soleamiento, Vientos, Profundidad de Planta) y 3 reglas geométricas concretas antes de iniciar el volumen en BIM.
```

### 3. Conexión MCP / Skill en tu flujo de trabajo

Si usas **Antigravity** o **Claude Code**, guarda `solar_shadow_audit.py` en `scripts/` de tu proyecto y añade esta instrucción en tu `SKILL.md`:

```markdown
Cuando el usuario pida analizar un solar o emplazamiento:
1. Solicita latitud y altura máxima normativa.
2. Ejecuta `python scripts/solar_shadow_audit.py <lat> <altura>` para obtener longitudes exactas de sombra.
3. Combina el JSON obtenido con el plano del solar para emitir recomendaciones de orientación, patios y retranqueos.
```
