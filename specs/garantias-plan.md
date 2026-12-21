# Plan de implementación · Garantías de repuestos

Basado en [spec_garantia.md](spec_garantia.md) y en el estado actual del módulo `servicio_tecnico` (Odoo 17).

## Estado actual relevante
- `servicio.orden` tiene `action_terminar` / `action_cancelar` que solo hacen `write` del estado.
- `servicio.orden.linea` **no tiene** campo de meses de garantía.
- No existen grupos de seguridad propios: `ir.model.access.csv` da lectura/escritura/creación/borrado completos a `base.group_user` sobre ambos modelos. Hoy cualquier usuario interno puede borrar órdenes.
- `AGENTS.md` está referenciado desde `CLAUDE.md` pero **no existe** en el repo (solo `plantillas/AGENTS.template.md`).

## 1. Archivos a crear o modificar

| Archivo | Acción | Qué cambia |
| --- | --- | --- |
| `servicio_tecnico/models/service_order_line.py` | Modificar | Agregar `meses_garantia = fields.Integer(default=0)` con `@api.constrains` (>= 0). Agregar `garantia_ids = One2many("servicio.garantia", "linea_id")` (para consultar/evitar duplicados). |
| `servicio_tecnico/models/service_order.py` | Modificar | `action_terminar`: tras el `write`, llamar a `_generar_garantias()`. Nuevo método `_generar_garantias()`. Nuevo `garantia_ids = One2many("servicio.garantia", "orden_id")` y `garantia_count` (opcional). Override de `unlink()` que lanza `UserError` si alguna orden tiene garantías. `action_cancelar` no cambia (no genera nada). |
| `servicio_tecnico/models/garantia.py` | **Crear** | Modelo `servicio.garantia` (ver abajo). |
| `servicio_tecnico/models/__init__.py` | Modificar | `from . import garantia`. |
| `servicio_tecnico/security/security.xml` | **Crear** | Categoría y grupos `group_servicio_tecnico` (Técnico) y `group_servicio_admin` (Administrador, `implied_ids` = técnico). |
| `servicio_tecnico/security/ir.model.access.csv` | Modificar | Reemplazar los accesos de `base.group_user` por accesos por grupo (ver paso 3). |
| `servicio_tecnico/views/garantia_views.xml` | **Crear** | Vista tree, form y search de garantías + acción. |
| `servicio_tecnico/views/service_order_views.xml` | Modificar | Columna `meses_garantia` en las líneas (visible solo si `tipo == 'repuesto'`); nueva pestaña "Garantías" con `garantia_ids` en modo solo lectura. |
| `servicio_tecnico/views/menus.xml` | Modificar | Menú "Garantías" bajo "Servicio Técnico". |
| `servicio_tecnico/__manifest__.py` | Modificar | Agregar `security/security.xml` (antes del CSV), `views/garantia_views.xml` (antes de `menus.xml`); subir versión a `17.0.1.1.0`. |
| `servicio_tecnico/tests/test_garantia.py` + `tests/__init__.py` | **Crear / Modificar** | Tests de cada criterio de aceptación. |

### Modelo `servicio.garantia`
- `orden_id` Many2one `servicio.orden`, required, `ondelete="restrict"`.
- `linea_id` Many2one `servicio.orden.linea`, required, `ondelete="restrict"`; `_sql_constraints` unique(`linea_id`) → garantiza la relación 1 a 1.
- `partner_id` related `orden_id.partner_id`, `store=True` (necesario para agrupar por cliente).
- `descripcion` related `linea_id.descripcion`, `store=True` (el "repuesto").
- `fecha_inicio` Date, required.
- `fecha_vencimiento` Date, required.
- `_rec_name` / `display_name` legible (p. ej. "OS/2026/0001 · Compresor").

## 2. Pasos en orden
1. Agregar `meses_garantia` a la línea + constraint, y la columna en la vista de la orden.
2. Crear `models/garantia.py` y registrarlo en `models/__init__.py`.
3. Crear `security/security.xml` con los dos grupos; reescribir el CSV de accesos:
   - `servicio.orden`: técnico r/w/c sin unlink; admin r/w/c/unlink.
   - `servicio.orden.linea`: técnico r/w/c/**unlink** (necesita borrar líneas al editar la orden); admin igual.
   - `servicio.garantia`: técnico r/w/c sin unlink (**create**: la crea el sistema; ver duda 3); admin r/w/c/unlink.
4. Implementar `_generar_garantias()` y engancharlo en `action_terminar`.
5. Implementar el bloqueo de `unlink()` en la orden.
6. Vistas de garantías (tree con `fecha_vencimiento`, search con filtro y group by, form), pestaña en la orden y menú.
7. Actualizar `__manifest__.py` (orden de carga: security.xml → CSV → data → vistas → menús).
8. Escribir tests; actualizar el módulo (`-u servicio_tecnico`) y correr la suite.

## 3. Cómo se cumple cada criterio de aceptación

| # | Criterio | Implementación | Test |
| --- | --- | --- | --- |
| 1 | Repuesto con 6 meses → garantía con inicio hoy y vencimiento hoy + 6 meses | `_generar_garantias()` itera `line_ids.filtered(lambda l: l.tipo == "repuesto" and l.meses_garantia > 0)` y crea con `fecha_inicio = fields.Date.context_today(self)` y `fecha_vencimiento = fecha_inicio + relativedelta(months=l.meses_garantia)` | Crear orden, `action_terminar`, comparar fechas |
| 2 | Mano de obra con 3 meses → sin garantía | El filtro exige `tipo == "repuesto"` | Línea `mano_obra` con meses=3 → `garantia_ids` vacío |
| 3 | Meses 0 o vacío → sin garantía | El filtro exige `meses_garantia > 0` (Integer vacío = 0) | Línea con 0 → sin garantía |
| 4 | Orden cancelada → sin garantías | `action_cancelar` no llama al generador | Cancelar y verificar vacío |
| 5 | Dos repuestos → exactamente 2 garantías | Una creación por línea + unique(`linea_id`); se omiten líneas que ya tengan garantía (idempotencia si se llama dos veces) | `assertEqual(len(...), 2)`; llamar dos veces no duplica |
| 6 | Técnico no puede borrar garantía | Sin `perm_unlink` para el grupo técnico | `with_user(tecnico)`, `assertRaises(AccessError)` |
| 7 | Admin sí puede borrar | `perm_unlink=1` para el grupo admin | `with_user(admin).unlink()` sin error |
| 8 | Orden con garantías no se borra | `unlink()` override con `UserError`; `ondelete="restrict"` en `orden_id` como segunda defensa | `assertRaises(UserError)` incluso como admin |
| 9 | Filtro "Vencen este mes" | `<filter name="vencen_mes">` con dominio dinámico: `[('fecha_vencimiento', '>=', context_today().strftime('%Y-%m-01')), ('fecha_vencimiento', '<', (context_today() + relativedelta(months=1, day=1)).strftime('%Y-%m-%d'))]`. Group by cliente: `<filter name="group_partner" context="{'group_by': 'partner_id'}">` | Test con `search` usando el mismo dominio; garantías con vencimiento este mes / otro mes. Verificación visual en UI |
| 10 | Formulario de orden muestra las garantías | Nueva pestaña "Garantías" con `garantia_ids` (readonly) | Test de `get_view`/`fields_view_get` que verifique el campo; comprobación visual |

## 4. Dudas y riesgos de la especificación

1. **Grupos inexistentes.** La spec habla de "técnico" y "administrador", pero el módulo no tiene esos roles. Hay que crearlos, y los usuarios actuales (que hoy usan `base.group_user`) **perderán acceso** hasta que se les asigne un grupo. Propuesta: asignar el grupo admin al usuario `base.user_admin` por data y avisar al cliente.
2. **Cambia el permiso de borrado de órdenes.** Hoy todos pueden borrar órdenes; con el plan solo el administrador (como dice la spec). Confirmar que es intencional.
3. **"Técnico puede editar garantías"**: ¿también crearlas a mano? La spec solo dice ver y editar. Propuesta: técnico con `create` (necesario si la generación se hace con su usuario) o generar con `sudo()`. Prefiero **sin sudo** y dar `create` a técnico; si se prefiere restringir, usar `sudo()` solo dentro de `_generar_garantias()`. A decidir.
4. **Meses de garantía editados después de terminar.** La garantía se genera una sola vez al terminar; cambiar `meses_garantia` luego no actualiza nada. ¿Se debe bloquear la edición en órdenes terminadas, o sincronizar? La spec no lo define.
5. **Borrar o editar una línea con garantía.** `ondelete="restrict"` impedirá borrar la línea (error de integridad poco amigable). Mejor un `unlink()` en la línea con `UserError` claro. Confirmar comportamiento deseado.
6. **Cambio de `tipo` o `descripcion` de la línea** tras generar la garantía: `descripcion` es related almacenado, cambiaría en la garantía. ¿Es aceptable o debe congelarse como dato propio (Char)? Propuesta: copiarla como Char propio para preservar el registro histórico, ya que el motivo del proyecto es poder verificar reclamos.
7. **Ejemplo de datos vs. secuencia.** La spec dice `OS/0001`, pero la secuencia actual genera `OS/2026/0001`. Es solo un ejemplo; no se cambia la secuencia.
8. **Cálculo de meses.** `relativedelta` clampa fin de mes (31-ene + 1 mes = 28-feb). Coincide con "meses completos" pero conviene confirmarlo con el cliente. El ejemplo de la spec (21-dic + 3 meses = 21-mar) se cumple.
9. **Fecha "hoy".** Se usa la fecha en la zona horaria del usuario (`context_today`), no la del servidor UTC; puede diferir cerca de medianoche.
10. **`action_terminar` sin guardas.** Hoy se puede llamar desde cualquier estado (por código/RPC), incluso sobre una orden cancelada, y generaría garantías. Propuesta: no generar si el estado previo era `cancelada`, o validar la transición. La spec dice que canceladas no generan, así que conviene añadir la guarda.
11. **Órdenes ya terminadas antes de actualizar el módulo** no tendrán garantías (sin migración; importación del Excel está fuera de alcance).
12. **Faltan criterios** para: seguridad del filtro con fechas en el borde del mes (primer/último día), y para el campo `meses_garantia` negativo (se agrega constraint, no está en la spec).
13. **Falta `AGENTS.md`** referenciado en `CLAUDE.md`; no bloquea este trabajo, pero las convenciones del proyecto no están disponibles para seguirlas.
