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


## Práctica 3 · Implementar paso a paso
Implementá solo el paso [N] de specs/garantias-plan.md, siguiendo AGENTS.md.
No toques nada que no sea de ese paso y no hagas commit.
Si el paso necesita algo que no está en el plan o en la especificación, frená y preguntame.
Al terminar, mostrame el diff y decime qué criterio de aceptación cubre.


## Práctica 3 · Control final contra la especificación
Compará todos los cambios contra main (incluidos los que no están commiteados) con specs/garantias.md.
Para cada criterio de aceptación, decime si se cumple, dónde está en el código y qué falta.
Si un criterio no se puede comprobar leyendo el código, decilo.
Revisá también si se implementó algo que no pide la especificación o que está fuera de alcance.
No cambies nada.



---


---

# Prompts de la Clase 4

## Práctica 1 · Usar un skill
Usá el skill especificacion con este pedido: [pegá el pedido].

## Práctica 1 · Crear un skill nuevo
Quiero convertir este prompt que repito seguido en un skill del equipo: [pegá el prompt].
Creá .agents/skills/<nombre>/SKILL.md con el mismo formato que los skills que ya están (name, description y los pasos).
La description tiene que decir claramente cuándo usarlo. Mostrámelo antes de guardarlo.

## Práctica 2 · Sin herramientas (antes de tocar el AGENTS.md)
Marta reporta: [pegá el reporte]. Ya lo reproduje. Encontrá la causa.

## Práctica 2 · Con herramientas (sesión nueva, después de sumar la sección al AGENTS.md)
Marta reporta: [pegá el reporte]. Ya lo reproduje. Encontrá la causa.

## Práctica 2 · Arreglo con test
Arreglá la causa que encontraste. Primero escribí un test que reproduzca el error de Marta y mostrame que falla; después hacé el arreglo y corré make test.
Si para arreglarlo hay que decidir algo del negocio, preguntame antes.

## Práctica 2 · Revisión
Usá el skill revisar para revisar los cambios de esta rama contra main y contra clase4/REPORTE.md.

## Práctica 3 · Pedir la revisión
Usá el skill revisar para revisar los cambios de esta rama contra main y contra clase4/PEDIDO.md.

---

# Clase 5

## Práctica 1 · Arreglar el CI en rojo (lo hace el docente)
El CI de este PR está en rojo. Corré make test, encontrá qué test falla y por qué, y arreglá el código, no el test. Explicame qué estaba mal antes de cambiar nada.

## Práctica 2 · Revisión antes del PR
Usá el skill revisar para revisar los cambios de esta rama contra main.

## Práctica 2 · Descripción del PR
Completá la plantilla de .github/pull_request_template.md para los cambios de esta rama y guardala en pr.md. Usá el resultado de la revisión que hicimos. No marques ningún punto del checklist que no hayamos hecho de verdad.

## Práctica 3 · AGENTS.md del equipo
Quiero armar el AGENTS.md que usaríamos en los proyectos reales de Criterium (Odoo, módulos a medida para clientes), no solo en este repo.
Partí de nuestro AGENTS.md y de clase5/README.md, práctica 3. Hacime primero las preguntas que necesites sobre cómo trabajamos; no inventes convenciones.
Guardalo en plantillas/AGENTS.criterium.md. Que sea corto: lo que no le sirva al agente, afuera.

