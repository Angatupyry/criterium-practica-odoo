# AGENTS.md · [Nombre del repositorio]

Instrucciones para agentes de código (Codex, Claude Code, Cursor, Copilot, Gemini).
Este archivo se lee al inicio de cada sesión. Mantenelo corto y concreto.

## Proyecto
- Qué es este repositorio: [ej. módulos propios de Odoo para clientes de Criterium]
- Versión de Odoo: [17.0]
- Cómo se despliega: [ej. odoo.sh, rama main → producción]

## Convenciones de código
- Nombres de modelos: [ej. `cliente.algo`, en español, con punto]
- Nombres de campos: [ej. snake_case en español; Many2one terminan en `_id`]
- Versión del módulo en el manifest: [ej. `17.0.x.y.z`]
- Estilo: [ej. PEP8, líneas de 100 caracteres]
- Vistas: [ej. un archivo por modelo, ids `view_<modelo>_<tipo>`]

## Reglas al cambiar código
- Siempre que agregues un modelo, agregá su línea en `security/ir.model.access.csv`.
- Siempre que agregues un archivo de datos o vistas, sumalo al `data` del manifest.
- En campos calculados almacenados, declará en `@api.depends` todos los campos de los que dependen, incluidos los de líneas (`line_ids.subtotal`).
- [Otra regla del equipo]

## Lo que no se toca
- [ej. módulos de terceros en `/addons_externos`]
- [ej. nada de datos reales de clientes en tests o ejemplos]

## Glosario del negocio
| Término | Significa |
| --- | --- |
| [ej. Orden de servicio] | [Pedido de un cliente para reparar o revisar un equipo] |
| [término] | [significado] |

## Herramientas que podés usar
Corré estos comandos vos mismo, sin pedirme que te pase nada:
- Ver el log del servidor: `make log` y leé `log.txt` (en Windows: `.\make log`)
- Comprobar un cambio: `make test` (en Windows: `.\make test`)
- Cargar cambios en Odoo: `make upgrade` (en Windows: `.\make upgrade`)

## Cómo verificar un cambio
- [ej. correr los tests: `odoo -d test -i servicio_tecnico --test-enable --stop-after-init`]
- Mostrar siempre el diff antes de aplicar cambios grandes.
