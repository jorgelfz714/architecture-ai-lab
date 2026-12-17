---
title: "Protocolo de Revisión para Edificios Técnicos (Laboratorios y Salud)"
titleEs: "Protocolo de Revisión para Edificios Técnicos (Laboratorios y Salud)"
titleEn: "Technical Review Protocol for Laboratory and Healthcare Facilities"
description: "Guía de auditoría especializada basada en los agentes **Lab Architect** y **Healthcare Architect** para módulos estructurales, instalaciones y bioseguridad."
category: "resource"
lang: "es"
date: "2027-01-13"
tags:
  - "Workflows"
  - "Laboratorios"
  - "Salud"
  - "Tipologías"
  - "Agents"
status: "published"
featured: false
resourceType: "Workflow Guide"
coverImage: "/graphics/cover-lab-healthcare-workflow.jpg"
---

# Protocolo de Revisión para Edificios Técnicos (Laboratorios y Salud)

En tipologías de alta densidad técnica, la arquitectura está gobernada por el **módulo estructural**, la **altura de pleno de instalaciones** y la **separación estricta de circuitos limpios y sucios**.

## Lista de control obligatoria
1. Verificación de modulación de bancada y rejilla estructural compatible.
2. Independencia de núcleos de suministro, residuos biológicos y circulación de pacientes o investigadores.

## Kit de Implementación con IA (Proyecto Real)

### 1. Prompt estructurado (listo para copiar)

```markdown
ROL: Revisor técnico senior especializado en arquitectura de laboratorios y edificios sanitarios (Lab & Healthcare Architect).
TAREA: Auditar la planta esquemática y sección técnica verificando modulación, plenos MEP y bioseguridad.

INPUTS:
- Retícula estructural y módulo de bancada: [ej. Pilar cada 6.40 m x 9.60 m; módulo de mesa 1.60 m]
- Altura entre forjados y canto de viga: [ej. 4.50 m entre forjados, canto 0.60 m]
- Esquema de zonas y niveles de contención/presión: [Listar salas limpias, sucias y pasillos]

OUTPUTS OBLIGATORIOS:
1. Validación de compatibilidad entre módulo de bancada y luz estructural (desperdicio de crujía).
2. Cálculo de pleno libre neto para conductos de extracción/climatización (mínimo recomendado >= 1.10 m en edificios técnicos).
3. Mapa de cruces prohibidos entre circuitos limpios, circulación de usuarios y evacuación de residuos biológicos.
```

### 2. Archivo `SKILL.md` para estudio (`lab-healthcare-review/SKILL.md`)

```markdown
---
name: lab-healthcare-review
description: Protocolo de auditoría técnica para laboratorios y centros de salud: modulación estructural, plenos MEP y segregación de circuitos.
---

# Lab & Healthcare Technical Review Skill

## Reglas de verificación obligatoria
1. **Módulo estructural:** Comprobar que la luz libre entre ejes de pilares es múltiplo exacto del módulo de equipamiento/bancada (ej. 1.50 m o 1.60 m) más tolerancia de partición.
2. **Pleno de instalaciones:** Exigir registro explícito de `altura_entre_forjados - canto_estructura - altura_libre_sala`. Marcar como `CRITICAL` cualquier pleno < 0.90 m en zonas de laboratorio húmedo o área quirúrgica.
3. **Bioseguridad y logística:** Verificar que existen esclusas o núcleos verticales independientes para:
   - Suministro estéril / material limpio
   - Residuos biosanitarios / material sucio
   - Circulación general de investigadores o pacientes
```

<!-- TARGET_COLLECTION: resources -->
<!-- NANO_BANANA_PROMPT: 3/4 isometric brushed aluminum tray on #E6EAED cyclorama, modular ceramic lab bay with dedicated slate-navy #1A1D34 service spine separated by a frosted emerald-green #6EE7B7 clean-corridor screen and tiny amber #EA7A1C pin, zero text. -->
