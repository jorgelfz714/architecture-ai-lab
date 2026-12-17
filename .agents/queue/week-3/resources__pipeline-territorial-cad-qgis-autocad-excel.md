---
title: "Pipeline Territorial y CAD Automatizado (QGIS + AutoCAD + Excel MCP)"
titleEs: "Pipeline Territorial y CAD Automatizado (QGIS + AutoCAD + Excel MCP)"
titleEn: "Automated Territorial and CAD Pipeline (QGIS + AutoCAD + Excel MCP)"
description: "Flujo conectado para extraer datos geoespaciales desde QGIS, generar planos DXF limpios en AutoCAD y consolidar cuadros de mediciones en Excel."
category: "resource"
lang: "es"
date: "2026-12-23"
tags:
  - "Workflows"
  - "QGIS"
  - "AutoCAD"
  - "Excel"
  - "MCP"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-qgis-cad-excel-workflow.jpg"
---

# Pipeline Territorial y CAD Automatizado (QGIS + AutoCAD + Excel MCP)

Conectar **QGIS MCP**, **AutoCAD MCP** y **Excel MCP** elimina la transcripción manual entre análisis urbano, dibujo 2D y hojas de cálculo.

## Secuencia del pipeline
1. **QGIS MCP:** extracción de parcelas, rasantes, usos de suelo y capas ambientales del ámbito.
2. **AutoCAD MCP:** generación estructurada de capas DXF normalizadas listas para base de proyecto.
3. **Excel MCP:** volcado automático de superficies, edificabilidad y cuadros comparativos con fórmulas activas.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado para pipeline territorial conectado

```text
ROL: Arquitecto urbanista y especialista en automatización GIS-CAD vía MCP.
INPUTS:
- Capa vectorial de parcelas catastrales (.gpkg / .geojson) en QGIS.
- Sistema de coordenadas de referencia (ej. EPSG:25830) y parámetros de edificabilidad.
- Plantilla de capas CAD del estudio y libro Excel destino.

TAREA:
1. QGIS MCP: filtra las parcelas seleccionadas, calcula superficie neta y extrae linderos y rasantes.
2. AutoCAD MCP: dibuja el contorno parcelario y retranqueos en capas DXF normalizadas.
3. Excel MCP: vuelca el cuadro de superficies y edificabilidad máxima con fórmulas activas de comprobación.

OUTPUTS:
- Ruta del archivo DXF generado y listado de capas creadas.
- Resumen tabular de edificabilidad consumida vs. permitida.
```

### 2. Configuración MCP multi-herramienta (`mcp_gis_cad_excel.json`)

```json
{
  "mcpServers": {
    "qgis-mcp": {
      "command": "python",
      "args": ["-m", "qgis_mcp_server", "--crs", "EPSG:25830"]
    },
    "autocad-mcp": {
      "command": "python",
      "args": ["-m", "autocad_mcp_server", "--template", "STD_URBANISMO.dwt"]
    },
    "excel-mcp": {
      "command": "npx",
      "args": ["-y", "@negokaz/excel-mcp-server"],
      "env": {
        "EXCEL_MCP_PAGING_CELLS_LIMIT": "4000"
      }
    }
  }
}
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, three aligned precision modules: ceramic contour map tile, slate-navy #1A1D34 CAD grid plate, and stepped aluminum data block connected by frosted emerald-green #6EE7B7 channel with tiny amber #EA7A1C pin, zero text. -->
