---
title: "Auditoría de Contratos, Propuestas Técnicas (RFP) y Actas de Reunión"
titleEs: "Auditoría de Contratos, Propuestas Técnicas (RFP) y Actas de Reunión"
titleEn: "Contract Risk Audit, RFP Response Builder, and Meeting Notes Workflow"
description: "Flujo operativo de negocio para detectar cláusulas de responsabilidad asimétricas, estructurar licitaciones y transformar notas sueltas en acuerdos trazables."
category: "resource"
lang: "es"
date: "2027-01-20"
tags:
  - "Workflows"
  - "Contratos"
  - "RFP"
  - "Actas"
  - "Gestión de Estudio"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-contracts-rfp-workflow.jpg"
---

# Auditoría de Contratos, Propuestas RFP y Actas de Reunión

Integra **Contract Review**, **RFP Response Builder** y **Meeting Notes** para blindar jurídicamente los encargos y responder licitaciones siguiendo exactamente el orden de criterios del pliego.

> **Regla de estudio:** la IA señala cláusulas de riesgo y redacta borradores estructurados; la firma legal y comercial pertenece siempre a la dirección del estudio.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Analista de operaciones, contratos y licitaciones para estudio de arquitectura.
MODO DE OPERACIÓN: [Contract Review | RFP Response Builder | Meeting Notes]

INPUTS:
- Documento fuente: [Pegar borrador de contrato, pliego RFP o notas brutas de reunión]
- Alcance contratado del estudio: [Fases incluidas y exclusiones expresas]

OUTPUTS OBLIGATORIOS según modo:
- Si `Contract Review`: Tabla de cláusulas asimétricas (penalizaciones, propiedad intelectual, pagos, responsabilidad ilimitada) + redacción alternativa equilibrada.
- Si `RFP Response Builder`: Esqueleto de propuesta siguiendo exactamente el orden y ponderación de criterios del pliego.
- Si `Meeting Notes`: Acta en tabla (`Decisión tomada | Responsable | Fecha límite | Bloqueos abiertos`).
```

### 2. Archivo `SKILL.md` para operaciones del estudio (`studio-legal-rfp-ops/SKILL.md`)

```markdown
---
name: studio-legal-rfp-ops
description: Audita contratos de arquitectura, estructura respuestas a licitaciones RFP y convierte notas de reunión en acuerdos trazables.
---

# Studio Legal & RFP Operations Skill

## Protocolo de seguridad
- Nunca aprobar ni dar por válido un contrato automáticamente; emitir siempre el aviso `REVISIÓN LEGAL OBLIGATORIA POR DIRECCIÓN`.
- En licitaciones (`RFP`), mapear cada apartado del borrador al epígrafe exacto y puntuación del pliego cliente.
- En actas (`Meeting Notes`), separar estrictamente **Acuerdos cerrados** de **Temas pendientes de decisión**.
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, twin ceramic and slate-navy #1A1D34 dossier blocks aligned by a frosted emerald-green #6EE7B7 compliance clasp and tiny amber #EA7A1C risk marker pin, zero text. -->
