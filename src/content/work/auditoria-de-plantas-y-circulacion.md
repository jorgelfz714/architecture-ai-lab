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
downloads: 174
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

---

## Kit de Implementación con IA (Proyecto Real)

### 1. System Prompt de Auditoría Multimodal (Visión + Programa)

Copia este prompt en tu agente multimodal (Claude / Gemini / GPT con visión) adjuntando el plano en PNG/PDF y el CSV/tabla de programa:

```text
Actúa como auditor técnico de plantas arquitectónicas. Analiza la planta adjunta y la tabla de programa objetivo bajo el estándar de medición [ESPECIFICAR: Útil / Construida / GFA].

Reglas estrictas:
- No inventes cotas ni superficies que no sean legibles en el plano o tabla.
- Si falta una cota crítica, escala gráfica o etiqueta, repórtalo en "indefiniciones".

Devuelve ÚNICAMENTE un JSON válido con esta estructura:
{
  "estandar_medicion": "string",
  "resuelto": ["string"],
  "omisiones_criticas": [
    {"elemento": "string", "ubicacion_aprox": "string", "riesgo": "alto|medio|bajo"}
  ],
  "conflictos_circulacion": [
    {"cruce": "string", "flujos_implicados": ["publico", "servicio"], "recomendacion": "string"}
  ],
  "desviaciones_superficie": [
    {"recinto": "string", "programa_m2": 0, "plano_m2": 0, "delta_pct": 0}
  ],
  "indefiniciones": ["string"]
}
```

### 2. Script Python de Auditoría y Cuadro de Áreas (`audit_floorplan.py`)

Este script toma un CSV exportado desde Revit/AutoCAD (`Room,Area_m2,Target_m2,Zone`) y calcula automáticamente el ratio útil/circulación y las desviaciones antes de pasarlo al modelo de lenguaje:

```python
import csv
import json
import sys

def audit_areas(csv_path: str, max_circulation_ratio: float = 0.22) -> dict:
    rooms, deviations = [], []
    total_net, total_circ = 0.0, 0.0

    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            area = float(row["Area_m2"])
            target = float(row["Target_m2"])
            zone = row["Zone"].strip().lower()
            total_net += area
            if "circ" in zone or "pasillo" in zone or "hall" in zone:
                total_circ += area
            delta_pct = round(((area - target) / target) * 100, 1) if target > 0 else 0.0
            if abs(delta_pct) > 10.0:
                deviations.append({
                    "recinto": row["Room"],
                    "programa_m2": target,
                    "plano_m2": area,
                    "delta_pct": delta_pct,
                })
            rooms.append(row["Room"])

    circ_ratio = round(total_circ / total_net, 3) if total_net > 0 else 0.0
    return {
        "total_net_m2": round(total_net, 2),
        "circulation_m2": round(total_circ, 2),
        "circulation_ratio": circ_ratio,
        "circulation_alert": circ_ratio > max_circulation_ratio,
        "deviations_over_10pct": deviations,
    }

if __name__ == "__main__":
    report = audit_areas(sys.argv[1])
    print(json.dumps(report, indent=2, ensure_ascii=False))
```

### 3. Skill reutilizable (`SKILL.md`) para tu Agente

Guarda este archivo en `.agents/skills/auditoria-plantas/SKILL.md` para que tu agente ejecute la auditoría siempre con el mismo protocolo:

```markdown
---
name: auditoria-plantas
description: Audita plantas en PDF/PNG y tablas CSV de áreas para detectar cruces de circulación y desviaciones de superficie.
---
1. Solicita o localiza el plano exportado (PDF/PNG) y la tabla de recintos (CSV).
2. Si existe CSV, ejecuta `python audit_floorplan.py <archivo.csv>` para obtener métricas deterministas.
3. Inspecciona visualmente la planta con el JSON de esquema de auditoría (resuelto, omisiones, circulaciones, indefiniciones).
4. Entrega un informe priorizado por riesgo normativo y constructivo.
```
