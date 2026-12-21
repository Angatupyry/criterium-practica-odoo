# Prompts de la Clase 1

## Práctica 1 · Que el agente explique el módulo
Explicame este módulo de Odoo como si yo fuera nuevo en el equipo:
qué problema de negocio resuelve, qué modelos tiene y cómo se relacionan,
qué ve el usuario en pantalla y qué permisos define.
No cambies ningún archivo.

## Práctica 1 · Encontrar el bug
Un usuario reporta que cuando cambia la cantidad de una línea en una orden ya guardada,
el total de la orden no se actualiza. Buscá la causa en el código y explicámela.
Todavía no cambies nada.

## Práctica 2 · Mismo pedido, con y sin AGENTS.md
Agregá a la orden de servicio un campo "Prioridad" (baja, media, alta) y mostralo en la vista de formulario y en la lista.
Mostrame el diff antes de aplicar.

## Práctica 3 · Cambio chico con revisión
Agregá a la orden de servicio un campo "Fecha prometida al cliente".
Debe aparecer en el formulario, en la lista, y la orden no se puede terminar si esa fecha está vacía.
Seguí las convenciones de AGENTS.md y mostrame el diff antes de aplicar.

## Práctica 2 · Atajo: que el agente arme el borrador del AGENTS.md
Usalo si tu grupo se traba. El agente arma el borrador y ustedes lo corrigen.

Leé este repositorio y armá un borrador de AGENTS.md en la raíz, usando plantillas/AGENTS.template.md como estructura.

Reglas:
- Escribilo en español.
- Incluí solo convenciones que se vean en el código (nombres de modelos, campos, ids de XML, versión del manifest, carpetas, estilo de tests). Basate en lo que hacen los archivos existentes, no en buenas prácticas generales de Odoo.
- Lo que no puedas deducir del código (glosario del negocio, despliegue, qué no se toca, reglas del equipo) dejalo marcado con [CONFIRMAR]. No inventes.
- Que sea corto: una línea por regla, sin explicaciones, menos de 60 líneas.
- Incluí una sección "Reglas al cambiar" con controles concretos al editar este módulo (CSV de permisos, lista data del manifest, @api.depends en campos calculados almacenados).
- No cambies ningún otro archivo.

Al terminar, mostrame el archivo y listá los [CONFIRMAR] como preguntas que tengo que responder.

### English version
Read this repository and draft an AGENTS.md file at the repo root, using plantillas/AGENTS.template.md as the structure.

Rules:
- Write the file in Spanish.
- Only include conventions you can actually observe in the code (naming of models, fields, XML ids, manifest version format, folder layout, test style). For each one, base it on what the existing files do, not on general Odoo best practices.
- For anything you cannot infer from the code (business glossary, deployment, what must not be touched, team rules), leave the line in place and mark it with [CONFIRMAR] instead of guessing.
- Keep it short: one line per rule, no explanations, under 60 lines total.
- Include a "Reglas al cambiar" section with concrete checks an agent must follow when editing this module (security CSV, manifest data list, @api.depends on stored computed fields).
- Do not modify any other file.

When you finish, show me the file and list the [CONFIRMAR] items as questions I should answer.


---

# Prompts de la Clase 2

## Práctica 2 · Plan antes de tocar código
Leé la especificación en specs/garantias.md y el código del módulo servicio_tecnico.
Escribí un plan de implementación en specs/garantias-plan.md con:
- qué archivos vas a crear o modificar y qué cambia en cada uno,
- los pasos en orden,
- cómo se cumple cada criterio de aceptación,
- dudas o riesgos que veas en la especificación.
No modifiques ningún otro archivo todavía.

### English version
Read the specification in specs/garantias.md and the code of the servicio_tecnico module.
Write an implementation plan in specs/garantias-plan.md with:
- which files you will create or modify and what changes in each,
- the steps in order,
- how each acceptance criterion is met,
- any doubts or risks you see in the specification.
Do not modify any other file yet.

## Práctica 3 · Implementar paso a paso
Implementá el paso [N] de specs/garantias-plan.md siguiendo AGENTS.md.
Mostrame el diff antes de aplicar y decime qué criterio de aceptación cubre.

### English version
Implement step [N] of specs/garantias-plan.md following AGENTS.md.
Show me the diff before applying it and tell me which acceptance criterion it covers.

## Práctica 3 · Control final contra la especificación
Revisá los cambios de esta rama contra specs/garantias.md.
Para cada criterio de aceptación, decime si se cumple, dónde en el código, y qué falta.
No cambies nada.

### English version
Review the changes on this branch against specs/garantias.md.
For each acceptance criterion, tell me whether it is met, where in the code, and what is missing.
Do not change anything.
