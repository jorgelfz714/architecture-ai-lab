---
title: "Sistema Algorítmico de Clasificación Espacial para Tejidos Urbanos"
titleEs: "Sistema Algorítmico de Clasificación Espacial para Tejidos Urbanos"
titleEn: "Algorithmic Spatial Classification System for Urban Fabrics"
description: "Investigación sobre la categorización automatizada de morfologías urbanas utilizando grafos y modelos espaciales."
category: "work"
date: "2026-09-18"
tags:
  - "Urbanismo"
  - "Sistemas Espaciales"
  - "Grafos"
topics:
  - "Site & Urban"
  - "Plans & Sections"
status: "published"
featured: true
downloads: 84
coverImage: "/graphics/cover-urban-classification.jpg"
---

# Sistema Algorítmico de Clasificación Espacial para Tejidos Urbanos

## Contexto
El crecimiento urbano contemporáneo suele generar fracturas morfológicas difíciles de catalogar mediante herramientas analíticas convencionales. Este proyecto desarrolla un sistema para mapear continuidades y discontinuidades espaciales.

## Metodología
Utilizando representaciones de redes axiales y grafos espaciales acoplados a modelos de aprendizaje automático, analizamos la accesibilidad y densidad de integración visual en sectores residenciales consolidados y áreas periurbanas.

## Hallazgos Clave
- La integración de Space Syntax con modelos de lenguaje permite traducir métricas de grafos en diagnósticos urbanos legibles para no especialistas.
- Se optimiza el tiempo de diagnóstico previo en estudios de impacto ambiental y planes directores.

---

## Kit de Implementación con IA (Proyecto Real)

### 1. Script Python de Grafo Viario e Integración Espacial (`urban_graph_audit.py`)

Para ejecutar una lectura real de conectividad sobre cualquier sector urbano sin depender de conjeturas visuales, descarga la red viaria desde OpenStreetMap con `osmnx` y `networkx`, calcula la centralidad de intermediación (*betweenness centrality*) y exporta un JSON listo para el agente:

```python
import json
import sys

try:
    import networkx as nx
    import osmnx as ox
    HAS_OSMNX = True
except ImportError:
    HAS_OSMNX = False


def analyze_urban_fabric(place_query: str, dist_m: int = 600, demo: bool = False) -> dict:
    if demo or not HAS_OSMNX:
        if not demo and not HAS_OSMNX:
            raise RuntimeError(
                "Faltan dependencias opcionales. Instala con: pip install osmnx networkx "
                "o ejecuta con --demo para probar con datos sintéticos."
            )
        return {
            "sector": f"{place_query} (DEMO)",
            "radius_m": dist_m,
            "node_count": 142,
            "edge_count": 218,
            "intersection_density_km2": 124.5,
            "avg_street_length_m": 88.4,
            "top_integration_nodes": [
                {"osm_node": 25419011, "betweenness": 0.1842},
                {"osm_node": 25419044, "betweenness": 0.1517},
                {"osm_node": 25419108, "betweenness": 0.1294},
            ],
        }

    # Descarga red peatonal/viaria alrededor de una dirección o coordenadas
    G = ox.graph_from_point(
        ox.geocode(place_query), dist=dist_m, network_type="walk"
    )
    G_undirected = nx.Graph(G)
    centrality = nx.betweenness_centrality(G_undirected, weight="length", normalized=True)
    top_nodes = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:8]

    stats = ox.basic_stats(G)
    return {
        "sector": place_query,
        "radius_m": dist_m,
        "node_count": G_undirected.number_of_nodes(),
        "edge_count": G_undirected.number_of_edges(),
        "intersection_density_km2": round(stats.get("intersection_density_km", 0), 2),
        "avg_street_length_m": round(stats.get("street_length_avg", 0), 2),
        "top_integration_nodes": [
            {"osm_node": n, "betweenness": round(score, 4)} for n, score in top_nodes
        ],
    }


if __name__ == "__main__":
    demo_mode = "--demo" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--demo"]
    query = args[0] if args else "Plaza Mayor, Madrid, Spain"
    print(json.dumps(analyze_urban_fabric(query, demo=demo_mode), indent=2, ensure_ascii=False))
```

### 2. Prompt de Interpretación Morfológica para el Agente

Una vez generado el JSON con `urban_graph_audit.py`, pásalo al modelo con este prompt:

```text
Actúa como urbanista analítico. A partir de las métricas de grafo espacial adjuntas (intersection_density_km2, avg_street_length_m y top_integration_nodes):

1. Clasifica la morfología del sector (trama ortogonal continua, tejido orgánico fragmentado o borde periurbano discontinuo) justificando con los números reales.
2. Identifica si la longitud media de tramo favorece la caminabilidad (< 110 m) o evidencia supermanzanas/barreras urbanas.
3. Propón 3 puntos prioritarios de acupuntura urbana o conexión peatonal basados en los nodos de mayor centralidad.
```
