---
title: "Renders Consistentes con IA desde Vistas de Revit (Sin Inventar el Edificio)"
titleEs: "Renders Consistentes con IA desde Vistas de Revit (Sin Inventar el Edificio)"
titleEn: "Consistent AI Renders from Revit Views (Without Inventing the Building)"
description: "Cómo construir un add-in en pyRevit que empaqueta múltiples vistas 3D sin márgenes y lee los materiales del modelo BIM para generar renders coherentes entre sí."
category: "resource"
lang: "es"
date: "2026-12-02"
tags:
  - "Revit"
  - "pyRevit"
  - "Rendering"
  - "BIM"
  - "Workflows"
topics:
  - "Renders & Visual"
  - "BIM & MCP"
status: "published"
featured: true
resourceType: "pyRevit + AI Pipeline"
downloads: 162
coverImage: "/graphics/cover-revit-consistent-renders.jpg"
---

# Renders Consistentes con IA desde Vistas de Revit

Uno de los fallos más habituales al renderizar arquitectura con inteligencia artificial es que cada vista parece pertenecer a un edificio distinto. El problema no se resuelve escribiendo mejores adjetivos en el prompt, sino cambiando la arquitectura de entrada y salida del flujo.

Este workflow documenta cómo montar un add-in ligero en **pyRevit** (sin compilar, basado en archivos `.py`) que no inventa geometría nueva: toma tus vistas 3D reales de **Revit**, lee los materiales asignados en el modelo BIM y mantiene coherencia visual estricta entre todas las escenas.

---

## Arquitectura del flujo en dos mitades

El sistema se divide en dos botones dentro de una pestaña propia en Revit (**Prepare** y **Finish**):

1. **Extracción desde el modelo (`Prepare`):**
   - Lista todas las vistas 3D del proyecto junto con su proyección, estilo visual y *View Template* asociado (donde ya están definidos el sol y las sombras).
   - Exporta las vistas seleccionadas y lee los **nombres y colores reales de los materiales** visibles en esas vistas. Si cambias un material en Revit, la descripción enviada al modelo generativo cambia automáticamente.
2. **Empaquetado único, generación 4K y recorte (`Finish`):**
   - Todas las vistas se empaquetan en **una sola imagen continua** antes de enviarse a la API generativa (por ejemplo, Nano Banana Pro + escalado Topaz).
   - Una vez devuelta la lámina en alta resolución, el segundo botón la recorta exactamente por las costuras originales para recuperar cada vista independiente.

---

## Tres reglas empíricas no negociables

1. **Cero separación entre vistas al empaquetar:** las vistas deben colocarse borde con borde sin márgenes blancos ni marcos. Si existe espacio vacío entre ellas, el modelo de imagen tiende a reordenar o deformar la composición.
2. **Cero reescalado al recortar la respuesta:** el recorte final debe hacerse exactamente sobre las coordenadas de entrada sin redimensionar, evitando desajustes de proporción entre vistas.
3. **No mencionar la iluminación en el prompt:** el sol y las sombras ya vienen calculados desde la plantilla de vista de Revit; añadir instrucciones de luz en texto introduce contradicciones entre ángulos de cámara.

---

## Requisitos mínimos

- **Autodesk Revit** (probado en Revit 2025) con al menos dos vistas 3D configuradas.
- **pyRevit** instalado (los add-ins en Python funcionan como carpetas con scripts `.py`, sin compilación en C#).
- **Asistente de programación** (Claude Desktop o similar) para redactar los scripts y guardar la clave API en configuración local (nunca dentro del código ni del prompt).

---

## Prompts para construir el add-in paso a paso

### Paso 1: Exportación de vistas y lectura de materiales BIM

```text
Quiero construir un add-in para Revit con pyRevit en dos mitades. Esta es la primera: extraer mis vistas 3D del modelo.
Empieza con lo mínimo que demuestre que el add-in carga: una pestaña y un botón visible en la cinta de Revit.
Luego, ese botón debe permitirme seleccionar varias vistas 3D y exportarlas como imágenes. También debe leer los materiales visibles en esas vistas junto con sus colores reales, ya que alimentarán el prompt de la segunda mitad.
Revisa primero cómo está configurado mi entorno antes de decidir la implementación y hazme una sola pregunta: sobre qué vistas debe operar y cómo están estructuradas. Nunca modifiques las vistas originales del modelo.
```

### Paso 2: Empaquetado sin márgenes, llamada asíncrona y recorte

```text
Segunda mitad: conectar la API de generación de imagen desde el add-in y devolver las vistas recortadas como archivos independientes.
Antes de escribir llamadas HTTP, consulta la documentación vigente del endpoint, la autenticación y el polling de estado de trabajos; no lo escribas de memoria.
Empaqueta las vistas exportadas en UNA SOLA IMAGEN borde con borde sin ningún espacio entre ellas. Genera a partir de esa única imagen en 4K y luego recorta el resultado por las costuras exactas sin redimensionar nada.
En el prompt enviado junto a la imagen, nombra los materiales tal como los reporta Revit (sin adjetivos decorativos), indica que cámara, geometría y distribución permanecen intactas y omite cualquier referencia a la iluminación.
Como la generación tarda minutos, no bloquees la interfaz de Revit esperando la respuesta: ejecuta la petición de forma asíncrona o en un proceso externo. Pregúntame dónde almacenar la clave API fuera del código y confirma el coste estimado antes de ejecutar.
```

### Paso 3: Script Python de Empaquetado sin Márgenes y Recorte Exacto (`stitch_and_crop_views.py`)

Este módulo determinista (compatible con `Pillow`) ejecuta las dos reglas físicas clave: empaquetar las vistas borde con borde (`pack`) y recortar el resultado exactamente por las costuras originales (`crop`) sin reescalar:

```python
import json
import os
import sys
from PIL import Image


def pack_views(image_paths: list[str], out_sheet: str, manifest_path: str) -> None:
    imgs = [Image.open(p).convert("RGB") for p in image_paths]
    total_w = sum(im.width for im in imgs)
    max_h = max(im.height for im in imgs)
    sheet = Image.new("RGB", (total_w, max_h))

    manifest = []
    x_offset = 0
    for path, im in zip(image_paths, imgs):
        sheet.paste(im, (x_offset, 0))
        manifest.append({
            "source": os.path.basename(path),
            "box": [x_offset, 0, x_offset + im.width, im.height],
        })
        x_offset += im.width

    sheet.save(out_sheet, quality=95)
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)


def crop_views(sheet_path: str, manifest_path: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    sheet = Image.open(sheet_path)
    manifest = json.load(open(manifest_path, encoding="utf-8"))
    for entry in manifest:
        cropped = sheet.crop(tuple(entry["box"]))
        cropped.save(os.path.join(out_dir, f"render_{entry['source']}"), quality=95)


if __name__ == "__main__":
    mode = sys.argv[1]  # "pack" o "crop"
    if mode == "pack":
        pack_views(sys.argv[4:], sys.argv[2], sys.argv[3])
    elif mode == "crop":
        crop_views(sys.argv[2], sys.argv[3], sys.argv[4])
```

---

## Por qué funciona

Generar vistas una por una —o pasar una primera imagen terminada como referencia— rompe la continuidad de juntas, reflejos y tono de materiales. **Colocar todas las vistas dentro de la misma imagen en el mismo instante** obliga al modelo generativo a resolver todo el edificio bajo una única coherencia física.
