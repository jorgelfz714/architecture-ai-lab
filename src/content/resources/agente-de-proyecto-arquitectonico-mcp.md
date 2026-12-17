---
title: "Configuración Real de un Agente Único de Proyecto para Arquitectura (Carpeta + Normativa + MCP)"
titleEs: "Configuración Real de un Agente Único de Proyecto para Arquitectura (Carpeta + Normativa + MCP)"
titleEn: "Real Setup of a Single Architectural Project Agent (Folder + Codes + MCP)"
description: "Cómo estructurar un agente de IA dedicado por proyecto conectando documentación local, códigos de edificación, memoria persistente en CLAUDE.md y un modelo BIM vivo mediante MCP."
category: "resource"
lang: "es"
date: "2026-12-01"
tags:
  - "Workflows"
  - "MCP"
  - "CLAUDE.md"
  - "BIM"
  - "Normativa"
topics:
  - "BIM & MCP"
  - "Codes & Audits"
status: "published"
featured: true
resourceType: "Agent Setup"
downloads: 134
coverImage: "/graphics/cover-project-agent-setup.jpg"
---

# Configuración Real de un Agente Único de Proyecto para Arquitectura

El salto productivo en arquitectura no ocurre al abrir un chat genérico para hacer preguntas aisladas, sino al construir **un agente único que conoce tu proyecto y opera directamente dentro de él**.

Esta guía documenta una configuración práctica y reproducible —utilizando la aplicación de escritorio de Claude junto con servidores locales **MCP (Model Context Protocol)**— para que un solo agente trabaje sobre la documentación real, la normativa vigente y el modelo BIM de una obra en curso sin necesidad de re-explicar el contexto en cada sesión.

---

## 1. Las cuatro piezas del sistema

Para que el agente deje de adivinar y trabaje con precisión técnica, la arquitectura del sistema se apoya en cuatro componentes locales:

1. **Carpeta única del proyecto (`/project`):**
   Toda la documentación viva concentrada en un solo directorio local: planos vigentes, especificaciones técnicas, RFIs e informes de consultores. En la aplicación de escritorio, se vincula directamente esa carpeta como espacio de trabajo para que el agente pueda leer y cruzar archivos reales.
2. **Normativa y códigos aplicables (`/codes`):**
   Los PDFs oficiales del código de edificación, la ordenanza urbanística municipal y los estándares de accesibilidad correspondientes a la parcela. Al mantenerlos en local y forzar su consulta directa, el agente cita artículos reales en lugar de recurrir a su memoria estadística de entrenamiento.
3. **Archivo de memoria persistente (`CLAUDE.md`):**
   Un documento breve en la raíz de la carpeta del proyecto que fija el contexto, las unidades, los estándares del estudio y las reglas de comportamiento que el agente lee automáticamente al iniciar cualquier tarea.
4. **Modelo BIM/CAD vivo conectado vía MCP:**
   Un servidor MCP local enlazado con **Revit** (o Archicad, Rhino, SketchUp) que permite al agente inspeccionar el modelo en tiempo real —elementos, vistas, advertencias, vínculos CAD— bajo reglas estrictas de solo lectura o confirmación previa antes de modificar geometría.

---

## 2. Plantilla base de `CLAUDE.md`

Guarda este archivo como `CLAUDE.md` en la raíz de la carpeta de tu proyecto y completa los campos entre corchetes. Mantenlo en torno a una página; cada vez que detectes que estás explicándole lo mismo dos veces al agente, añade una línea aquí.

```markdown
# Proyecto: [Nombre del proyecto]

## Contexto del proyecto
- [Dirección / Emplazamiento]. [Tipología edilicia], [número de plantas], [superficie aproximada m²].
- Fase actual: [Anteproyecto / Proyecto Básico / Ejecución / Dirección de Obra].
- Próximo hito o entrega: [fecha y entregable].

## Normativa aplicable
- [Código Técnico / Código de Edificación + edición], [Ordenanza Urbanística Municipal], [Normativa de accesibilidad].
- Los PDFs oficiales están en `/codes`. Cita siempre el número de artículo o cláusula exacta desde esos archivos; nunca respondas de memoria.

## Estructura de carpetas
- `/drawings`  juegos de planos vigentes
- `/specs`     memorias y especificaciones técnicas
- `/rfis`      consultas de obra (RFIs) y respuestas
- `/notes`     actas de reunión y decisiones tomadas

## Estándares de trabajo
- Sistema métrico decimal (m / cm / mm) primero. Respuestas concisas; prioriza listas estructuradas frente a párrafos largos.
- [Estándar interno de nomenclatura, ej.: NIVEL - TIPO - ZONA]

## Alertar siempre sobre
- Cualquier contradicción entre la normativa y los planos o especificaciones.
- Cualquier dato ausente o ambiguo: indícalo explícitamente en lugar de suponerlo.

## Restricciones estrictas (No hacer)
- No modificar el modelo BIM/Revit sin confirmación explícita previa.
- No enviar correos ni publicar información externa en mi nombre.
```

---

## 2.5. Configuración MCP (`claude_desktop_config.json`)

Para que el agente lea tu carpeta local (`/project` + `/codes`) y consulte el modelo BIM en paralelo, registra estos dos servidores en `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "project-filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:/Proyectos/MiProyecto/project",
        "C:/Proyectos/MiProyecto/codes"
      ]
    },
    "revit-connector": {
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

---

## 3. Tres flujos operativos inmediatos

Una vez configuradas las cuatro piezas, el mismo agente puede ejecutar tareas de alto desgaste operativo sin re-explicar el proyecto:

### A. Auditoría normativa con cita literal
Consulta puntual sobre parámetros urbanísticos o de seguridad contra incendios respaldada por el texto oficial del directorio `/codes`.

```text
Tienes acceso a la carpeta del proyecto y a la normativa aplicable como referencia en `/codes`.
Utiliza [indicar documento: ordenanza urbanística / código de edificación; verifica las rutas locales].
Mi proyecto está ubicado en [dirección / parcela] y corresponde a un [uso / tipología, ej. edificio cultural y comercial de 4 plantas].

Localiza el requisito exacto para [parámetro buscado: ej. dotación mínima de plazas / ocupación máxima / sectorización contra incendios].
Devuelve el número de artículo o cláusula exacta, cita textualmente el fragmento aplicable e indica de qué documento normativo proviene.
```

### B. Control de calidad (QA) del modelo BIM vía MCP
Inspección automatizada de errores recurrentes antes de emitir una entrega o compartir el modelo con consultores externos.

```text
Utilizando el modelo de Revit conectado mediante MCP, ejecuta una auditoría de QA para detectar incidencias recurrentes:
1. Incumplimientos de nomenclatura estándar.
2. Elementos sin etiquetar o con parámetros obligatorios vacíos.
3. Vínculos CAD residuales o importaciones sueltas.
4. Advertencias (warnings) activas sin resolver.

Limita el alcance a [ámbito: ej. planta de nivel 2 / núcleo de circulaciones / modelo completo].
Devuelve una lista agrupada por tipo de incidencia, ordenada por gravedad, indicando para cada caso el Element ID y la vista donde aparece.
```

### C. Preparación de actas y resúmenes previos a reunión
Síntesis rápida del estado real del proyecto cruzando documentación interna, RFIs y correspondencia reciente.

```text
Lee la carpeta del proyecto (`/rfis`, `/notes`, `/specs`) y los correos recientes vinculados al proyecto, y redacta un brief de una sola página para prepararme para [reunión: ej. reunión de coordinación con ingenierías del jueves / comité con el cliente].

Incluye:
- Estado actual de RFIs.
- Puntos abiertos pendientes de respuesta.
- Decisiones cerradas desde la última acta.
- Próximo hito crítico.

Mantén la extensión en una página exacta y sitúa cualquier tema urgente o bloqueante al inicio.
```

---

## 4. Criterio de implementación en el estudio

La diferencia entre "usar IA" y **tener un sistema de IA montado alrededor del proyecto** radica en la fricción que desaparece después de la primera configuración:

- **Qué aporta valor inmediato:** centralizar archivos en una estructura predecible, fijar reglas de no-alucinación en `CLAUDE.md` y conectar el modelo en modo lectura para auditorías rápidas.
- **Dónde está el punto crítico:** el primer montaje requiere disciplina (ordenar carpetas, depurar qué PDFs normativos aplican y configurar el puente MCP local con el software BIM). Una vez resuelta la primera plantilla, replicarla en cada nuevo encargo toma minutos.
- **Límite de responsabilidad:** el agente acelera la búsqueda normativa, el QA de modelo y la síntesis documental, pero **la validación técnica, la coordinación interdisciplinar y la firma profesional siguen siendo íntegramente del arquitecto**.
