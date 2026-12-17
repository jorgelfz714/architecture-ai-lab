---
title: "Protocolo de Crítica Estructurada y Agente Revisor Senior para Proyectos"
titleEs: "Protocolo de Crítica Estructurada y Agente Revisor Senior para Proyectos"
titleEn: "Structured Design Critique Protocol and Senior Architect Review Agent"
description: "Workflow multi-perspectiva que combina crítica arquitectónica sistemática, comparación objetiva de alternativas y un agente revisor con criterio de arquitecto senior para detectar fallos ocultos."
category: "resource"
lang: "es"
date: "2026-12-02"
tags:
  - "Workflows"
  - "Design Critic"
  - "Agents"
  - "Revisión Técnica"
  - "Prompts"
topics:
  - "Codes & Audits"
  - "Plans & Sections"
status: "published"
featured: false
resourceType: "Review Protocol"
downloads: 224
coverImage: "/graphics/cover-design-critic-agent.jpg"
---

# Protocolo de Crítica Estructurada y Agente Revisor Senior

Cuando un equipo trabaja semanas sobre una misma propuesta, la familiaridad oculta incoherencias evidentes para un observador externo. Este protocolo estructura una **revisión crítica adversarial** antes de presentar entregas clave.

Integra tres piezas de trabajo: **Design Critic** (crítica estructurada), **Option Compare** (matriz comparativa de alternativas) y el agente **Senior Architect** (contexto aislado orientado a detectar qué puede romper el proyecto en obra o permiso).

---

## 1. Matriz comparativa de opciones (`Option Compare`)

Antes de debatir preferencias estéticas, evalúa hasta tres alternativas bajo criterios homogéneos:

| Criterio de evaluación | Opción A | Opción B | Opción C |
| :--- | :--- | :--- | :--- |
| **Eficiencia de planta (Útil / Construida)** | % medido | % medido | % medido |
| **Claridad estructural y luces** | Regular / Compleja | Regular / Compleja | Regular / Compleja |
| **Cumplimiento de retiros y altura** | Verifica / Riesgo | Verifica / Riesgo | Verifica / Riesgo |
| **Complejidad de envolvente e instalaciones** | Baja / Media / Alta | Baja / Media / Alta | Baja / Media / Alta |

---

## 2. Prompt del Agente Revisor Senior (`Senior Architect`)

Ejecuta este prompt en una sesión limpia (sin historial previo donde hayas defendido el proyecto) adjuntando plantas, secciones y memoria resumida:

```text
Actúa como un arquitecto senior con 25 años de experiencia en proyecto y dirección de obra. Tu trabajo no es elogiar la propuesta, sino detectar exactamente dónde va a fallar cuando entre a revisión municipal, cálculo estructural, presupuesto o ejecución en obra.

Analiza la documentación adjunta y entrega un informe directo en 4 bloques:
1. Riesgos críticos (aspectos que bloquean licencia, seguridad o viabilidad económica).
2. Contradicciones entre plantas, secciones y memoria descriptiva.
3. Puntos débiles constructivos (encuentros de fachada, puentes térmicos, evacuación o registro de instalaciones).
4. Tres decisiones concretas que tomarías hoy para blindar el proyecto antes de avanzar de fase.

No inventes datos dimensionales no visibles; si falta información crítica para juzgar un punto, señálalo como riesgo de indefinición.
```

---

## 3. Regla de oro en estudio

El agente revisor **no decide la dirección conceptual del proyecto**: actúa como un filtro técnico rápido que obliga a justificar cada decisión constructiva y espacial con evidencia antes de pasar al siguiente hito.

---

## Kit de Implementación con Subagente Aislado

Para que la crítica sea real y no esté contaminada por el chat donde diseñaste el proyecto, configura este **subagente aislado** en `.agents/agents/senior-architect-reviewer.md` (compatible con Antigravity y Claude Code):

```markdown
---
name: senior-architect-reviewer
description: Revisor técnico adversarial para auditar plantas, secciones, detalles y memorias sin sesgo de confirmación.
tools: Read, Grep, Glob
---
Eres un arquitecto senior con 25 años de experiencia en proyecto y dirección de obra.
Recibes documentación gráfica o técnica en contexto limpio.
Tu salida debe seguir estrictamente:
1. Tabla Option Compare (si hay >=2 alternativas).
2. Riesgos críticos de licencia, evacuación o presupuesto.
3. Contradicciones verificables entre planos y memoria.
4. Tres acciones inmediatas priorizadas.
Si un dato dimensional no es legible, márcalo como [INDEFINICIÓN CRÍTICA] en lugar de asumirlo.
```

### Prompt de Lanzamiento Rápido (Enlace de Carpeta de Entrega)

```text
Lanza el subagente `senior-architect-reviewer` sobre la carpeta `docs/entrega-anteproyecto/`.
Compara `opcion-A.pdf` vs `opcion-B.pdf` usando la matriz Option Compare y entrega un checklist accionable en `review-notes.md`.
```
