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
