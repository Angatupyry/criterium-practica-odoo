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

# Prompts de la Clase 3

## Práctica 1 · Tests desde los criterios
Leé clase3/CRITERIOS.md y los tests que ya hay en servicio_tecnico/tests/.
Escribí un test por cada criterio que todavía no tenga uno, con el mismo estilo (TransactionCase).
Para los permisos, creá un usuario técnico dentro del test.
No cambies el código del módulo. Mostrame los tests antes de crearlos.

## Práctica 1 · ¿El test prueba lo que dice?
Para cada test nuevo, decime qué cambio en el código del módulo lo haría fallar.
No cambies nada.

## Práctica 2 · Diagnóstico con el log
 ### 1
Marta reporta: [pegá el reporte].
Este es el log del servidor cuando pasó: [pegá el log o adjuntá log.txt].
Encontrá la causa en el código y explicámela. Todavía no cambies nada.

### 2
Marta reporta que Juan, un técnico, no puede terminar órdenes con repuestos. A ella, que es administradora, sí le funciona.
Lo reproduje entrando con el usuario tecnico y me sale este error: pegar error

Reglas que no se pueden romper (de specs/garantias.md o clase3/CRITERIOS.md):
- Los técnicos pueden ver y editar garantías, pero NO borrarlas.
- Solo el administrador puede borrar garantías.

Antes de cambiar nada:
1. Explicame qué operación falla, sobre qué modelo, con qué usuario, y qué línea del código o de la configuración lo bloquea.
2. Explicame por qué al administrador le funciona y al técnico no.
3. Proponeme al menos dos formas de arreglarlo y, para cada una, qué riesgo tiene y si respeta las reglas de arriba.
4. Recomendame una y decime por qué.

Cuando elija una opción: aplicala, agregá un test que termine una orden con un usuario técnico, y corré make test para confirmar que el test de "el técnico no puede borrar" sigue pasando.

## Práctica 2 · Arreglo con test
Aplicá el arreglo que propusiste y agregá un test que hubiera detectado este bug.
Mostrame el diff antes de aplicar.

## Práctica 3 · Plan de migración
Tenemos que migrar el módulo servicio_tecnico de Odoo 17 a Odoo 18.
Este es el error que da make dev18: [pegá el error].
Ese error es solo el primero: Odoo los muestra de a uno. Revisá todo el módulo (manifest, modelos, vistas, permisos, tests) y anticipá todos los cambios que exige Odoo 18.
Escribí un plan en specs/migracion-18.md, archivo por archivo, separando:
- cambios necesarios para que instale y funcione en Odoo 18,
- mejoras opcionales que no hacen falta ahora.
Marcá cualquier cambio del que no estés seguro.
Incluí cómo vamos a verificar: make test pasa en Odoo 17 antes de migrar, y make test18 pasa después.
No toques el código hasta que apruebe el plan.

## Práctica 3 · Migrar y verificar
Aplicá solo los cambios necesarios de specs/migracion-18.md, no las mejoras opcionales. Mostrame el diff antes de aplicar.
Después corré make test18. Si algo falla, explicame por qué antes de arreglarlo.
No modifiques los tests para que pasen: si un test falla, el problema está en la migración, salvo que me demuestres que el test está mal.
Si hace falta un cambio que no estaba en el plan, agregalo primero a specs/migracion-18.md y avisame.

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
