# AGENTS.md · Servicio técnico (práctica Criterium)

Instrucciones para agentes de código. Se leen al inicio de cada sesión.

## Proyecto
- Módulo propio de Odoo 17: `servicio_tecnico`, para gestionar órdenes de reparación de equipos de clientes.
- Se levanta con Docker Compose (`docker-compose.yml`); el código del repo se monta en `/mnt/extra-addons`.

## Convenciones de código
- Modelos con nombre en español y punto: `servicio.orden`, `servicio.orden.linea`.
- Campos en snake_case y en español; los Many2one terminan en `_id` y los One2many en `_ids`.
- Versión del manifest: `17.0.x.y.z`.
- Vistas en `views/`, un archivo por modelo. Permisos en `security/ir.model.access.csv`.

## Reglas al cambiar código
- Todo modelo nuevo lleva su línea en `security/ir.model.access.csv`.
- Todo archivo de vistas o datos nuevo va en el `data` del manifest.
- En campos calculados almacenados, declará en `@api.depends` todo lo que usa el cálculo.
- Las reglas de negocio van en el modelo, no solo en la vista.
- Si un cambio necesita una decisión del negocio, preguntá antes de decidir.

## Lo que no se toca
- Los módulos estándar de Odoo.
- Nada de datos reales de clientes en tests o ejemplos.

## Glosario del negocio
| Término | Significa |
| --- | --- |
| Orden de servicio | Pedido de un cliente para reparar o revisar un equipo |
| Línea | Trabajo (mano de obra) o repuesto de una orden |
| Técnico asignado | Usuario de Odoo que hace el trabajo |

## Herramientas que podés usar
Corré estos comandos vos mismo, sin pedirme que te pase nada:
- Ver el log del servidor: `make log` y leé `log.txt` (en Windows: `.\make log`)
- Comprobar un cambio: `make test` (en Windows: `.\make test`)
- Cargar cambios en Odoo: `make upgrade` (en Windows: `.\make upgrade`)

## Cómo verificar un cambio
- Correr `make test` y que pase todo.
- Mostrar el diff antes de aplicar cambios grandes.
