---
title: "Guía de Conexión Revit × Claude vía MCP (pyRevit Routes + uv)"
titleEs: "Guía de Conexión Revit × Claude vía MCP (pyRevit Routes + uv)"
titleEn: "Revit × Claude MCP Connection Guide (pyRevit Routes + uv)"
description: "Paso a paso técnico para conectar Autodesk Revit con Claude Desktop mediante un servidor MCP local en Python, permitiendo auditar, consultar y modificar modelos BIM en lenguaje natural."
category: "resource"
lang: "es"
date: "2026-12-01"
tags:
  - "Revit"
  - "MCP"
  - "BIM"
  - "pyRevit"
  - "Workflows"
topics:
  - "BIM & MCP"
status: "published"
featured: true
resourceType: "MCP Connection Guide"
downloads: 186
coverImage: "/graphics/cover-revit-claude-mcp.jpg"
---

# Guía de Conexión Revit × Claude vía MCP

Conectar la aplicación de escritorio de Claude directamente a una sesión activa de **Autodesk Revit** permite leer parámetros, auditar incidencias y ejecutar cambios sobre el modelo BIM en lenguaje natural, sin exportar archivos intermedios.

Esta guía documenta la configuración local basada en **pyRevit Routes**, el servidor **MCP Server for Revit Python** y **uv**.

---

## Compatibilidad de versiones

| Versión de Revit | Soporte con pyRevit | Estado recomendado |
| :--- | :--- | :--- |
| **Revit 2024 – 2026** | Versión actual estable de pyRevit | Estable (probado en producción en Revit 2025) |
| **Revit 2027** | Requiere `pyRevit 6.4.0` o superior | Experimental — verificar siempre el endpoint de estado antes de operar |

---

## Instalación paso a paso

### Paso 1: Instalar pyRevit y activar Routes
1. Instala **pyRevit** en tu entorno Windows para la versión de Revit correspondiente.
2. Abre la configuración de pyRevit y activa **Routes**.
   - *Qué es Routes:* el servidor HTTP local (puerto **`48884`**) que actúa como puente entre Revit y los clientes MCP externos.

### Paso 2: Instalar la extensión MCP en Revit
1. Dentro de Revit, ve a la pestaña **pyRevit > Extensions**.
2. Busca **MCP Server for Revit Python Extension** (`mcp-server-for-revit-python`), haz clic en **Install extension** y deja que pyRevit recargue.
3. Verifica que el puente local responde abriendo en tu navegador:
   ```text
   http://localhost:48884/revit_mcp/status/
   ```
   Debes recibir una respuesta JSON con `"status": "active"`.

### Paso 3: Instalar `uv` y registrar el servidor en Claude Desktop
1. Instala **uv** (gestor ultrarrápido de entornos Python) y asegúrate de que quede disponible en tu `PATH`.
2. En **Claude Desktop**, ve a **Settings > Developer > Edit Config** para abrir `claude_desktop_config.json` y añade la entrada `"Revit Connector"`:

```json
{
  "mcpServers": {
    "Revit Connector": {
      "command": "uv",
      "args": [
        "run",
        "--with",
        "mcp[cli]",
        "mcp",
        "run",
        "C:/Users/TU_USUARIO/AppData/Roaming/pyRevit/Extensions/mcp-server-for-revit-python.extension/main.py"
      ]
    }
  }
}
```

> **Nota de ruta:** `main.py` se encuentra dentro de la carpeta de la extensión en `%APPDATA%\pyRevit\Extensions`. Escribe siempre la ruta absoluta utilizando **barras inclinadas hacia adelante (`/`)**.

### Paso 4: Reiniciar y verificar la conexión
1. Cierra por completo **Claude Desktop** (asegurándote de que no quede en segundo plano en la bandeja del sistema) y vuelve a abrirlo.
2. Abre un proyecto en **Revit**.
3. Pide a Claude: *"Verifica el estado de Revit"*. Si el enlace funciona correctamente, responderá devolviendo el nombre exacto del modelo abierto.

---

## Atajo: automatizar los Pasos 2 y 3 con Claude Code

Si ya tienes **Claude Code** instalado en tu terminal, puedes delegarle la clonación de la extensión y la configuración del JSON ejecutando `claude` y pegando esta instrucción (los Pasos 1 y 4 siguen haciéndose manualmente):

```text
Install the Revit MCP server from https://github.com/mcp-servers-for-revit/mcp-server-for-revit-python
for use with Claude Desktop on Windows:
1. Clone the repo into %APPDATA%\pyRevit\Extensions, renaming the folder to end in ".extension".
2. Install uv if it isn't already on PATH.
3. Add a "Revit Connector" entry to mcpServers in my claude_desktop_config.json that runs
   the repo's main.py with uv (the README's "Connecting to Claude Desktop" section has the JSON).
4. Tell me what I still need to do by hand in Revit and Claude Desktop.
```

---

## Ejemplo de prompt estructurado para generación BIM inicial

Para probar la capacidad de modelado geométrico controlado sobre un proyecto vacío o de estudio en Revit, utiliza especificaciones constructivas explícitas en lugar de descripciones vagas:

```text
Diseña en Revit un pabellón de estudio y galería arquitectónica de una sola planta con proporciones constructivas realistas y práctica estándar de edificación.

REQUISITOS DE PROGRAMA
• Área principal de taller abierto y mesa de maquetas
• Sala de exposición / galería iluminada hacia la terraza posterior
• Oficina técnica privada junto al acceso principal
• Sala de archivo de planos e impresión
• Núcleo de 2 aseos y cuarto técnico / instalaciones
• Terraza posterior cubierta
• Circulación central estrictamente necesaria (minimizar pasillos residuales)

REQUISITOS CONSTRUCTIVOS
• Una sola planta, huella en forma de L
• Losa de cimentación de hormigón sobre terreno y zapatas corridas
• Muros exteriores de fachada de 200 mm y tabiquería interior de 100 mm
• Cubierta inclinada de baja pendiente con aleros de 600 mm, imposta y sofito
• Altura libre interior de 3,00 m
• Puerta de acceso principal, puerta vidriada hacia terraza y ventanales amplios hacia la terraza posterior
```

---

## Reglas críticas si escribes código de Revit API vía MCP

Al ejecutar scripts o secuencias de comandos contra la API de Revit a través del puente MCP, ten presentes estas tres limitaciones técnicas observadas en práctica:

1. **No uses `time.sleep()` ni `RefreshActiveView()` dentro de un bucle de transacciones:** la siguiente llamada a `Transaction.Start()` será rechazada silenciosamente por Revit. Si necesitas que los elementos aparezcan uno a uno de forma progresiva, ejecuta una llamada de herramienta independiente por cada elemento.
2. **Activa cada `FamilySymbol` en su propia transacción independiente** antes de intentar colocar instancias de esa familia en el modelo.
3. **Vuelve a leer siempre el estado del modelo después de cualquier error:** una llamada que devuelve un mensaje de error puede haber confirmado (`Commit`) parte de su transacción antes de fallar.
