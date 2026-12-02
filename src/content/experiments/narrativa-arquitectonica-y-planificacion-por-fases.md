---
title: "Evaluación de Síntesis de Narrativa Arquitectónica y Secuenciación por Fases"
titleEs: "Evaluación de Síntesis de Narrativa Arquitectónica y Secuenciación por Fases"
titleEn: "Evaluation of Architectural Narrative Synthesis and Construction Phasing"
description: "Experimento empírico sobre cómo los modelos de lenguaje traducen documentación técnica dispersa en narrativas claras para clientes y planes de ejecución por fases en edificios operativos."
category: "experiment"
lang: "es"
date: "2026-12-02"
tags:
  - "Experiments"
  - "Design Narrative"
  - "Phasing"
  - "Brief Review"
  - "Workflows"
topics:
  - "Workflows & Strategy"
  - "Renders & Visual"
status: "published"
featured: false
question: "¿Pueden los modelos de lenguaje sintetizar simultáneamente la narrativa conceptual de un proyecto y una secuencia realista de obra por fases sin perder restricciones operativas?"
idCode: "EXP_006"
readingTime: "8 min read"
peerReviewed: true
tools:
  - "Brief Review"
  - "Design Narrative"
  - "Phasing Study"
coverImage: "/graphics/cover-narrative-phasing-exp.jpg"
---

# Evaluación de Síntesis de Narrativa Arquitectónica y Secuenciación por Fases

## Pregunta e hipótesis

**Pregunta:** ¿Hasta qué punto un agente de IA puede extraer las decisiones reales de un encargo (combinando **Brief Review**, **Design Narrative** y **Phasing Study**) para producir memorias comprensibles para terceros y planes de obra por fases en edificios que deben seguir funcionando durante la intervención?

**Hipótesis:** El modelo tendrá un rendimiento alto al detectar contradicciones en el programa y redactar la narrativa conceptual, pero necesitará restricciones explícitas humanas para no proponer secuencias de obra físicamente incompatibles con instalaciones activas o rutas de evacuación.

---

## Metodología de prueba

Se evaluó un pipeline en tres etapas sobre documentación técnica de intervención y ampliación de un equipamiento existente operativo:

1. **Auditoría del encargo (`Brief Review`):** detección de vacíos, supuestos implícitos y contradicciones entre superficie demandada, presupuesto y plazos.
2. **Construcción de narrativa (`Design Narrative`):** redacción de la tesis del proyecto para un lector no técnico que no estuvo en las reuniones de diseño, evitando jerga vacía.
3. **Secuenciación de obra (`Phasing Study`):** división de la intervención en 3 fases manteniendo operando las áreas activas, sus accesos y salidas de emergencia.

---

## Resultados observados

### Qué funcionó con alta precisión
- **Detección de brechas en el brief:** el modelo identificó rápidamente requisitos incompatibles (por ejemplo, áreas solicitadas que superaban el 115% de la superficie neta disponible o fases simultáneas sin zona de acopio).
- **Claridad narrativa:** al prohibir adjetivos genéricos y exigir explicar *qué problema resuelve cada decisión espacial*, las memorias resultaron directamente utilizables tras una edición ligera.

### Dónde aparecieron fallos
- **Continuidad de instalaciones en obra:** en el primer intento de secuenciación por fases, el modelo propuso clausurar un núcleo vertical antes de habilitar la ruta alternativa de evacuación e ignoró el desvío temporal de montantes mecánicas.
- **Dependencia de contexto explícito:** sin un listado claro de qué sectores del edificio no pueden interrumpir servicio ni un solo día, el algoritmo optimiza por comodidad geométrica y no por logística real de obra.

---

## Conclusiones aplicables

1. **Separar diagnóstico de secuencia:** utilizar la IA primero para auditar contradicciones del brief y redactar la narrativa; después, fijar manualmente las restricciones inamovibles de evacuación e instalaciones antes de pedir propuestas de fases.
2. **El valor está en la estructura, no en la retórica:** una buena narrativa arquitectónica generada con IA nace de alimentar decisiones espaciales verificadas, nunca de pedir "texto inspirador".
