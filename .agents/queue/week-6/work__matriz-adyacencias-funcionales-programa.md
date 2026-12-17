---
title: "Matriz de Adyacencias Funcionales y Control Dinámico de Programa"
titleEs: "Matriz de Adyacencias Funcionales y Control Dinámico de Programa"
titleEn: "Functional Adjacency Matrix and Live Space Program Controller"
description: "Herramienta de estructuración programática (**Adjacency Matrix** + **Space Program**) basada en flujos reales de movimiento y control continuo de m²."
category: "work"
lang: "es"
date: "2027-01-13"
tags:
  - "Tools"
  - "Programa"
  - "Adyacencias"
  - "Flujos"
  - "Sistemas Espaciales"
status: "published"
featured: false
coverImage: "/graphics/cover-adjacency-matrix-tool.jpg"
---

# Matriz de Adyacencias Funcionales y Control Dinámico de Programa

Una matriz de adyacencias útil no se construye por intuición, sino por **quién circula realmente entre qué recintos y con qué frecuencia**.

## Funcionalidades
- Clasificación de vínculos (directo, acústicamente aislado, visual o restringido).
- Comparación en vivo entre superficie objetivo del encargo y superficie neta diseñada por cada recinto.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Especialista en programación funcional y flujos arquitectónicos.
TAREA: Construir una matriz de adyacencias basada en frecuencia real de circulación y auditar el programa de superficies.

INPUTS:
- Listado de recintos con m² objetivo del encargo y m² actuales en diseño: [Pegar tabla]
- Perfiles de usuario y flujos diarios (personal, público, logística, mantenimiento): [Describir recorridos]

OUTPUTS OBLIGATORIOS:
1. Matriz de adyacencias con código estricto:
   - `D`: Vínculo directo inmediato
   - `A`: Aislamiento acústico obligatorio
   - `V`: Conexión visual sin paso físico
   - `R`: Acceso restringido / segregado
2. Tabla de control de superficie (`Objetivo vs. Diseñado vs. Desviación %`) destacando recintos con desviación > ±5%.
```

### 2. Script ejecutable en Python (`adjacency_controller.py`)

```python
#!/usr/bin/env python3
"""Controlador dinámico de desviaciones de programa y conflictos de adyacencia."""
import json

def audit_program_and_adjacencies(rooms: list[dict], rules: list[dict]) -> dict:
    area_alerts = []
    for r in rooms:
        delta = r["designed_m2"] - r["target_m2"]
        pct = (delta / r["target_m2"]) * 100 if r["target_m2"] else 0.0
        if abs(pct) > 5.0:
            area_alerts.append(f"{r['name']}: {delta:+.1f} m² ({pct:+.1f}%)")

    zone_map = {r["name"]: r["zone"] for r in rooms}
    adjacency_conflicts = []
    for rule in rules:
        same_zone = zone_map.get(rule["a"]) == zone_map.get(rule["b"])
        if rule["link"] == "R" and same_zone:
            adjacency_conflicts.append(f"Conflicto restringido: {rule['a']} y {rule['b']} comparten zona '{zone_map.get(rule['a'])}'.")
        if rule["link"] == "D" and not same_zone:
            adjacency_conflicts.append(f"Adyacencia directa rota: {rule['a']} y {rule['b']} están en zonas distintas.")

    return {"area_alerts": area_alerts, "adjacency_conflicts": adjacency_conflicts}

if __name__ == "__main__":
    sample_rooms = [
        {"name": "Vestíbulo", "zone": "Z1", "target_m2": 120.0, "designed_m2": 135.0},
        {"name": "Muelle Carga", "zone": "Z1", "target_m2": 80.0, "designed_m2": 80.0},
        {"name": "Sala Control", "zone": "Z2", "target_m2": 45.0, "designed_m2": 44.0},
    ]
    sample_rules = [
        {"a": "Vestíbulo", "b": "Muelle Carga", "link": "R"},
        {"a": "Vestíbulo", "b": "Sala Control", "link": "D"},
    ]
    report = audit_program_and_adjacencies(sample_rooms, sample_rules)
    print(json.dumps(report, indent=2, ensure_ascii=False))
```

<!-- TARGET_COLLECTION: work -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, precision 4x4 grid of matte ceramic and slate-navy #1A1D34 program blocks connected by inlaid frosted periwinkle-blue #7C9CE5 adjacency channels and tiny amber #EA7A1C pin, zero text. -->
