---
title: "Auditoría Crítica de Plantas, Flujos de Circulación y Cómputo de Superficies"
titleEs: "Auditoría Crítica de Plantas, Flujos de Circulación y Cómputo de Superficies"
titleEn: "Critical Floor Plan Audit, Circulation Flows, and Area Measurement"
description: "Herramienta analítica que combina lectura crítica de plantas, trazado de recorridos funcionales y control normativo de superficies para detectar conflictos espaciales antes de desarrollar el proyecto."
category: "work"
lang: "es"
date: "2026-12-02"
tags:
  - "Tools"
  - "Plan Review"
  - "Circulación"
  - "Superficies"
  - "Sistemas Espaciales"
topics:
  - "Plans & Sections"
  - "Codes & Audits"
status: "published"
featured: true
coverImage: "/graphics/cover-plan-review-tool.jpg"
---

# Auditoría Crítica de Plantas, Flujos de Circulación y Cómputo de Superficies

Una planta arquitectónica rara vez falla por la forma de una habitación aislada; suele fallar en lo que queda implícito entre ellas: cruces de circulaciones incompatibles, áreas residuales no computadas o incoherencias entre la superficie útil proyectada y el estándar de medición adoptado.

Esta utilidad analítica integra tres módulos complementarios de inspección temprana —**Plan Review**, **Circulation Study** y **Area Measurement**— diseñados para auditar documentación gráfica y tablas de programa antes de pasar a detalle constructivo.

---

## Arquitectura de los 3 módulos integrados

### 1. Lectura crítica de planta (`Plan Review`)
Inspecciona cada nivel proyectado desde tres preguntas directas:
- **Qué está resuelto:** jerarquía de accesos, relación estructura-cerramiento y proporción de recintos principales.
- **Qué falta:** núcleos húmedos sin ventilación o registro, cuartos técnicos subdimensionados, ausencia de almacenamiento operativo o puntos ciegos de evacuación.
- **Qué implica:** consecuencias espaciales y constructivas no declaradas (por ejemplo, luces estructurales excesivas o tabiquería dependiente de falsos techos complejos).

### 2. Trazado real de recorridos (`Circulation Study`)
En lugar de asumir la circulación por etiquetas de plano, traza los flujos efectivos de usuarios, logística y mantenimiento:
- Detecta intersecciones conflictivas entre recorridos públicos y circuitos de servicio o carga.
- Identifica cuellos de botella en vestíbulos, cambios de nivel y núcleos verticales.
- Mide la relación entre superficie de paso y superficie servida para eliminar pasillos muertos.

### 3. Gobernanza de superficies (`Area Measurement`)
Establece qué estándar de medición rige el encargo (**superficie útil**, **construida propia**, **construida con comunes** o **GFA / NIA**) y audita partida por partida qué recintos computan al 100%, al 50% o quedan excluidos, evitando desviaciones presupuestarias en fases posteriores.

---

## Flujo de aplicación en estudio

1. Exportar la planta en PDF/PNG con escala gráfica visible y adjuntar la tabla de programa objetivo.
2. Ejecutar primero la auditoría de **estándar de medición** para fijar una base numérica única.
3. Correr el análisis de **circulaciones incompatibles** y el reporte de omisiones sobre la planta vigente.
4. Validar manualmente cada observación sobre el modelo CAD/BIM antes de emitir la revisión al cliente.
