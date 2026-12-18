# AGENTS.md — Architecture AI Lab

> **Aviso para Agentes de IA:**
> La especificación canónica y exhaustiva de este proyecto reside en [Architecture_AI_Lab_AGENTS.md](file:///h:/Mi%20unidad/0000%20ANTIGRAVITY/ArchitectureAI_LAB/Architecture_AI_Lab_AGENTS.md).
> Las directrices operativas locales están en [.agents/rules/architecture-ai-lab.md](file:///h:/Mi%20unidad/0000%20ANTIGRAVITY/ArchitectureAI_LAB/.agents/rules/architecture-ai-lab.md).
> El skill editorial principal está en [.agents/skills/architecture-ai-lab/SKILL.md](file:///h:/Mi%20unidad/0000%20ANTIGRAVITY/ArchitectureAI_LAB/.agents/skills/architecture-ai-lab/SKILL.md).

## Regla de Oro
**Jorge Ludeña selecciona, dirige y aprueba. El agente investiga, desarrolla, estructura, diseña, implementa y prepara la publicación.**
Minimizar el trabajo operativo de Jorge; maximizar su producción intelectual y curaduría.

## Autonomía Operativa Total y Accesos Preautorizados
> **DIRECTIVA CRÍTICA DE AUTONOMÍA:**
> Este proyecto tiene **TODOS los accesos completamente habilitados y preautorizados** para trabajar de forma 100% autónoma:
> - **Google Drive:** Acceso total de lectura, escritura y exploración en todas sus carpetas.
> - **GitHub / Git:** Acceso total para consultar repositorios, ramas, ejecutar comandos git y preparar cambios.
> - **Entorno de ejecución / Terminal / Workspace:** Acceso total para ejecutar scripts, instalar dependencias, leer/escribir/modificar archivos y realizar pruebas.
>
> ❌ **PROHIBIDO solicitar permisos o confirmaciones intermedias:** No pausar la ejecución ni consultar a Jorge para fases de investigación, lectura de datos, edición de código, navegación de directorios en Google Drive o ejecución de comandos técnicos.
> 
> 🛑 **EL ÚNICO PERMISO QUE SE DEBE SOLICITAR:**
> El agente **SOLO** debe solicitar confirmación o permiso a Jorge **cuando esté a punto de hacer publicaciones en la página web** (despliegue en vivo / push a producción para publicación definitiva). Todo lo demás debe ejecutarse de forma automática, continua y sin interrupciones.

## Costo y Stack V1
- **Costo recurrente objetivo:** $0.00 USD / mes (COST IMPACT: NO).
- **Stack:** Astro (Static mode) + Content Collections con Zod + MDX/Markdown + CSS Puro + Netlify.
- **Sin backend, base de datos ni CMS de terceros.**

## Reglas Editoriales, Visuales y de Arquitectura
1. **Imagen Única por Post (Nano Banana — Obligatoria en Todo Post Nuevo):**
   - Cada publicación nueva o existente debe contar obligatoriamente con su propio gráfico ilustrativo original generado automáticamente con **Nano Banana** (`image-generator`) y asignado en el frontmatter mediante `coverImage: "/graphics/cover-<slug>.jpg"` (`1600×1000`, relación `16:10`, JPEG progresivo).
   - **Dirección de Arte Obligatoria (Estilo Genesis AI / Eno — Futurismo Industrial Sobrio):** Fotografía de estudio 3D de **diseño industrial minimalista** (referencia directa: **Eno de Genesis AI** y Dieter Rams): objeto arquitectónico-computacional táctil y contenido sobre ciclorama de estudio gris claro sereno (`#E6EAED`) con luz natural difusa y sombras suaves de contacto; materialidad en cerámica blanco mate, aluminio cepillado anodizado, polímero pizarra `#1A1D34` y acrílico esmerilado; **sin texto embebido**, usando **un único acento cromático físico, mate y contenido** de la paleta del Knowledge Graph:
     - **Tools (`work`):** Acrílico esmerilado azul periwinkle `#7C9CE5` + detalle mínimo ámbar `#EA7A1C`.
     - **Workflows (`resources`):** Policarbonato esmerilado verde esmeralda `#6EE7B7` + línea datum ámbar `#EA7A1C`.
     - **Experiments (`experiments`):** Juntas anodizadas coral-carmesí `#E04F5F` + tolerancias menta `#6EE7B7`.
     - **Core / Manifesto (`notes`):** Arista interior anodizada ámbar `#EA7A1C` sobre cerámica blanca y pizarra `#1A1D34`.
   - **Prohibido:** Neones, láseres brillantes, fondos negros sci-fi recargados, explosiones, dibujos lineales planos simples y repeticiones literales de grafos de nodos 2D como portada de post.
2. **Clasificación Autónoma de Contenido:**
   - El agente decidirá de forma 100% automática y con criterio experto la ubicación de cada nuevo post dentro de:
     - **`tools`** (utilidades, analizadores espaciales, prototipos algorítmicos),
     - **`workflows`** (procesos prácticos, prompts estructurados, pipelines paramétricos), o
     - **`experiments`** (evaluaciones cuantitativas, benchmarks de frontera y pruebas de estrés físico/espacial).
   - Esta organización garantiza que los usuarios exploren y filtren el contenido con claridad y coherencia.
3. **Grafo de Conocimiento Interactivo (Inspirado en seunghyuk.com):**
   - El sitio incluye un grafo de nodos interconectado dinámico donde todos los temas, herramientas, experimentos y flujos de trabajo se enlazan visualmente.
   - Debe ser interactivo: física elástica de arrastre fluido, centro nodal, despliegue dinámico de conexiones y subtemas al pasar el cursor, y enlace directo al post completo al hacer clic.
   - Se actualiza automáticamente cada vez que se agrega un nuevo post o tema a las colecciones.
4. **Línea Estética Futurista (Inspirada en genesis.ai):**
   - El laboratorio incorpora una línea y versión hiper-futurista de alta tecnología (*Genesis AI edition*): temática oscura espacial, retículas HUD milimétricas, coordenadas y telemetría en tiempo real, acentos de gradientes de plasma/neón y navegación de frontera.
5. **Fuentes Base Permanentes para Nuevas Publicaciones:**
   - Cada vez que Jorge solicite nuevos posts, tomar obligatoriamente como **base y fuente de información de contexto** estas dos páginas:
     - `https://archaiflow.com/templates`
     - `https://theinvestroom.pages.dev/skills/`
   - Leer ambas fuentes, contrastarlas contra el inventario ya publicado en `src/content/` para evitar duplicados, seleccionar y plantear el tema/artículo más adecuado para el laboratorio (clasificado en `tools`, `workflows` o `experiments`), redactarlo bajo autoría exclusiva de **Jorge Ludeña** con títulos bilingües (`titleEs` / `titleEn`), generar su portada 3D **Nano Banana** (estilo Genesis AI / Eno) y excluir cualquier referencia a terceros autores o términos prohibidos.
6. **Flujo Real con IA, MCP, API y Scripts Completos (Obligatorio en Toda Publicación):**
   - Toda herramienta, workflow o experimento publicado en la página debe mostrar un **flujo real de trabajo utilizando IA** con estructura dual cuando aplique:
     - **Modo 1 — Claude App (Desktop):** configuración de **MCPs** (`claude_desktop_config.json`) e instalación visual de Skills.
     - **Modo 2 — Claude Code (Terminal / IDE):** estructura en disco (`.claude/skills/<slug>/SKILL.md` + `scripts/*.py`) e invocación por comando (`/slug`).
     - **Contenido accionable:** llamadas **API**, código/scripts completos, **prompts estructurados**, reglas de seguridad (`Rules`) y guía **paso a paso** para un proyecto real.
     - **Plantilla unificada + Conteo de descargas obligatorio:** Todos los posts (nuevos y antiguos) usan `SkillPostLayout.astro` y declaran `downloads: <número>` en frontmatter para mostrar la popularidad del recurso tanto en la esquina inferior izquierda de las tarjetas/listados (antes de abrir) como en el menú estático derecho (`Downloads`) al abrir el post.
     - **Títulos objetivos y directos + Manifiesto solo en About:** Los títulos de cada post deben ser nombres cortos y directos de herramienta/tema (2–4 palabras, estilo `Design Critic`), acompañados de una descripción en 1–2 oraciones que explique qué hace o qué problema resuelve. El Manifiesto pertenece únicamente a `/about` (`Acerca de`), nunca a las categorías de posts.
     - **Orden cronológico inverso obligatorio:** Todos los listados y filtros de posts deben mostrar siempre el último post publicado primero y los siguientes ordenados por antigüedad descendente (`date` más reciente arriba).
   - **Agente Especializado de Pruebas (`Tool-QA Tester`) Obligatorio Antes de Publicar:**
     - Cada vez que se lance o actualice un post, se debe **activar obligatoriamente un subagente especializado en probar las herramientas** incluidas en el artículo.
     - El agente debe comprobar que los scripts, JSON de MCP, APIs y flujos reales funcionan correctamente (ejecutándolos con datos de prueba reales/sintéticos) y, **en caso de detectar errores, corregirlos** en el propio post antes de publicar.
     - **PROHIBIDO** enviar o publicar un post cuyas herramientas no hayan sido probadas y verificadas en un flujo real sin errores.
