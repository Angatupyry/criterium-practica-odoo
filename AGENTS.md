# AGENTS.md · criterium-practica-odoo

Instrucciones para agentes de código (Codex, Claude Code, Cursor, Copilot, Gemini).
Este archivo se lee al inicio de cada sesión. Mantenelo corto y concreto.

## Proyecto
- Qué es este repositorio: módulo de Odoo `servicio_tecnico` (órdenes de servicio técnico para clientes), práctica del curso Ciclo de Desarrollo con IA.
- Versión de Odoo: 17.0 (imagen `odoo:17`; existe también un perfil `v18` en docker-compose para pruebas).
- Cómo se despliega: PENDIENTE (no hay configuración de despliegue en el repo; solo Docker local y CI de tests).

## Convenciones de código
- Nombres de modelos: `servicio.<algo>` en español, con punto (`servicio.orden`, `servicio.orden.linea`).
- Nombres de campos: snake_case; los de negocio en español (`fecha`, `descripcion`, `cantidad`); los Many2one terminan en `_id` (`partner_id`, `tecnico_id`, `orden_id`) y los One2many en `_ids` (`line_ids`).
- Versión del módulo en el manifest: `17.0.x.y.z` (hoy `17.0.1.1.0`).
- Estilo: PENDIENTE (no hay linter ni configuración; el código existente sigue PEP8).
- Vistas: `views/service_order_views.xml` y `views/menus.xml`; ids `view_servicio_orden_<tipo>`, `action_servicio_orden`, `menu_servicio_*`. Si se agrega un modelo, la regla de un archivo por modelo está PENDIENTE de confirmar.
- Archivos Python de modelos en `servicio_tecnico/models/` (`service_order*.py`, `service_warranty.py`); vistas de garantías en `views/service_warranty_views.xml`.

## Reglas al cambiar código
- Siempre que agregues un modelo, agregá su línea en `security/ir.model.access.csv`.
- Siempre que agregues un archivo de datos o vistas, sumalo al `data` del manifest.
- En campos calculados almacenados, declará en `@api.depends` todos los campos de los que dependen, incluidos los de líneas (`line_ids.subtotal`).
- Todo cambio de comportamiento lleva su test en `servicio_tecnico/tests/` (y se importa en `tests/__init__.py`).
- Otras reglas del equipo: PENDIENTE.

## Lo que no se toca
- PENDIENTE (no hay módulos de terceros en el repo).
- Nada de datos reales de clientes en tests o ejemplos (los clientes de la práctica son ficticios).

## Glosario del negocio
| Término | Significa |
| --- | --- |
| Orden de servicio (`servicio.orden`) | Pedido de un cliente para reparar o revisar un equipo. Estados: borrador, en curso, terminada, cancelada |
| Línea (`servicio.orden.linea`) | Trabajo (mano de obra) o repuesto de una orden, con cantidad, precio y descuento |
| Técnico | Usuario (`res.users`) asignado a la orden |
| Garantía (`servicio.garantia`) | Cobertura de un repuesto cambiado: se crea al terminar la orden, por cada repuesto con meses de garantía. Nadie la borra desde la app |

## Herramientas que podés usar
Corré estos comandos vos mismo, sin pedirme que te pase nada:
- Ver el log del servidor: `make log` y leé `log.txt` (en Windows: `.\make log`)
- Comprobar un cambio: `make test` (en Windows: `.\make test`)
- Cargar cambios en Odoo: `make upgrade` (en Windows: `.\make upgrade`)

## Cómo verificar un cambio
- Correr los tests: `make test` (equivale a `odoo -d test -i servicio_tecnico --test-enable --test-tags /servicio_tecnico`). El CI corre lo mismo en cada PR.
- Para ver el cambio en la app: `make upgrade` y abrir http://localhost:8069/web?db=demo.
- Mostrar siempre el diff antes de aplicar cambios grandes.
