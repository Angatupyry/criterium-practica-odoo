# Plan de implementación · Garantías de repuestos

## Archivos a tocar

| Archivo | Acción |
| --- | --- |
| `servicio_tecnico/models/service_order_line.py` | Agregar campo `meses_garantia` |
| `servicio_tecnico/models/garantia.py` | Crear nuevo modelo `servicio.garantia` |
| `servicio_tecnico/models/__init__.py` | Importar el nuevo modelo |
| `servicio_tecnico/models/service_order.py` | Modificar `action_terminar` para crear garantías; agregar `garantia_ids` One2many; agregar `unlink` override |
| `servicio_tecnico/security/ir.model.access.csv` | Agregar filas para `servicio.garantia` (técnico: sin unlink; admin: con unlink) |
| `servicio_tecnico/views/garantia_views.xml` | Crear vistas tree/form, action, filtro "Vencen este mes", group by cliente |
| `servicio_tecnico/views/service_order_views.xml` | Agregar pestaña "Garantías" en el formulario de orden; agregar campo `meses_garantia` en el tree de líneas |
| `servicio_tecnico/views/menus.xml` | Agregar ítem de menú "Garantías" bajo "Servicio Técnico" |
| `servicio_tecnico/__manifest__.py` | Agregar `views/garantia_views.xml` al key `data` |
| `servicio_tecnico/tests/test_garantias.py` | Tests por criterio de aceptación |

## Pasos ordenados

### Paso 1 — Campo `meses_garantia` en línea
**Archivo:** `servicio_tecnico/models/service_order_line.py`
Agregar `meses_garantia = fields.Integer(string="Meses garantía", default=0)`.
**Criterio cubierto:** base para todos los criterios de creación de garantía.

### Paso 2 — Modelo `servicio.garantia`
**Archivo:** `servicio_tecnico/models/garantia.py` (nuevo)
Campos: `orden_id` (Many2one servicio.orden), `linea_id` (Many2one servicio.orden.linea), `partner_id` (related orden_id.partner_id, store=True), `descripcion` (related linea_id.descripcion, store=True), `fecha_inicio` (Date), `fecha_vencimiento` (Date, computed desde fecha_inicio + meses).
Importar en `models/__init__.py`.
**Criterios cubiertos:** CA-1 (campos del registro), CA-9 (fecha_vencimiento calculada).

### Paso 3 — Lógica de creación en `action_terminar`
**Archivo:** `servicio_tecnico/models/service_order.py`
En `action_terminar`: iterar `line_ids` donde `tipo == 'repuesto'` y `meses_garantia > 0`; para cada una crear un `servicio.garantia` con `fecha_inicio = fields.Date.today()`.
Agregar `garantia_ids = fields.One2many('servicio.garantia', 'orden_id', string='Garantías')`.
**Criterios cubiertos:** CA-1, CA-2, CA-3, CA-4, CA-5.

### Paso 4 — Override `unlink` en orden (protección borrado)
**Archivo:** `servicio_tecnico/models/service_order.py`
Override `unlink`: si alguna orden en `self` tiene `garantia_ids`, lanzar `UserError`.
**Criterio cubierto:** CA-8.

### Paso 5 — Seguridad (access rules)
**Archivo:** `servicio_tecnico/security/ir.model.access.csv`
- `access_servicio_garantia_user`: group_user, read=1, write=1, create=1, unlink=**0**.
- `access_servicio_garantia_manager`: group_system (base.group_system), read=1, write=1, create=1, unlink=1.
**Criterios cubiertos:** CA-6, CA-7.

### Paso 6 — Vistas de garantía
**Archivo:** `servicio_tecnico/views/garantia_views.xml` (nuevo)
- Vista tree con columnas: partner_id, descripcion, orden_id, fecha_inicio, fecha_vencimiento.
- Vista form con los mismos campos (readonly salvo fecha si fuera necesario).
- `ir.actions.act_window` con `search_default_vence_este_mes` y filtro `Vencen este mes` (domain sobre fecha_vencimiento dentro del mes actual) en la vista search.
- Group by cliente en la vista search.
Agregar el archivo en `__manifest__.py` data.
**Criterios cubiertos:** CA-9, CA-10 (lista).

### Paso 7 — Pestaña Garantías en formulario de orden + campo meses en líneas
**Archivo:** `servicio_tecnico/views/service_order_views.xml`
- En el tree editable de `line_ids` agregar columna `meses_garantia` (visible solo cuando tipo == 'repuesto').
- En el notebook agregar `<page string="Garantías">` con `<field name="garantia_ids">` (readonly tree).
**Criterio cubierto:** CA-10 (ver garantías en la orden).

### Paso 8 — Menú Garantías
**Archivo:** `servicio_tecnico/views/menus.xml`
Agregar `<menuitem>` "Garantías" bajo `menu_servicio_root` apuntando al action de garantías.

### Paso 9 — Tests
**Archivo:** `servicio_tecnico/tests/test_garantias.py` (nuevo)
Un test por criterio de aceptación (CA-1 a CA-10).
Importar en `servicio_tecnico/tests/__init__.py`.

## Cómo se verifica cada criterio de aceptación

| CA | Dónde vive la lógica | Cómo se prueba |
| --- | --- | --- |
| CA-1 (garantía creada al terminar) | `service_order.py:action_terminar` | test: orden con repuesto 6m → terminar → `garantia_ids` tiene 1 registro con fechas correctas |
| CA-2 (mano de obra no genera garantía) | mismo `action_terminar` (filtro tipo) | test: línea mano_obra con meses → terminar → `garantia_ids` vacío |
| CA-3 (meses=0 no genera garantía) | mismo (filtro meses_garantia > 0) | test: repuesto con meses=0 → terminar → `garantia_ids` vacío |
| CA-4 (cancelar no genera garantía) | `action_cancelar` no llama al generador | test: orden con repuesto 6m → cancelar → `garantia_ids` vacío |
| CA-5 (dos líneas → dos garantías) | `action_terminar` itera todas las líneas | test: 2 repuestos con garantía → terminar → len(garantia_ids) == 2 |
| CA-6 (técnico no puede borrar) | `ir.model.access.csv` unlink=0 para group_user | test: `garantia.with_user(tecnico).unlink()` → AccessError |
| CA-7 (admin puede borrar) | `ir.model.access.csv` unlink=1 para group_system | test: `garantia.with_user(admin).unlink()` → sin error |
| CA-8 (no borrar orden con garantías) | `service_order.py:unlink` override | test: orden con garantía → `orden.unlink()` → UserError |
| CA-9 (filtro vencen este mes) | domain en vista search | test: garantía con vencimiento este mes + una fuera → filtrar → solo aparece la de este mes |
| CA-10 (garantías en formulario de orden) | `service_order_views.xml` pestaña Garantías | verificación visual; test cubre que `garantia_ids` es accesible desde la orden |
