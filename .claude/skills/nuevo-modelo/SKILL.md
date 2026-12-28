---
name: nuevo-modelo
description: Crea un modelo nuevo de Odoo completo en servicio_tecnico, con permisos, vistas, menú, manifest y test, para que no quede nada a medias. Usalo cuando haya que agregar una entidad nueva.
---

# Modelo nuevo en Odoo, sin olvidos

Para el modelo que te pidan, mostrame primero qué vas a crear y esperá mi aprobación. Después, de a un paso, mostrando el diff de cada uno:

1. **Modelo:** `servicio_tecnico/models/<nombre>.py`, con `_name`, `_description` y los campos, siguiendo las convenciones del `AGENTS.md`.
2. **Import:** agregalo en `servicio_tecnico/models/__init__.py`. Sin esto, Odoo no lo carga.
3. **Permisos:** una línea por grupo en `servicio_tecnico/security/ir.model.access.csv`. Preguntame qué puede hacer cada grupo; no des todos los permisos por defecto.
4. **Vistas:** `servicio_tecnico/views/<nombre>_views.xml` con lista, formulario, búsqueda y la acción.
5. **Menú:** en `servicio_tecnico/views/menus.xml`.
6. **Manifest:** sumá el XML nuevo a `data` en `__manifest__.py` y subí la versión.
7. **Test:** al menos uno en `servicio_tecnico/tests/`, importado en `tests/__init__.py`.
8. **Verificación:** corré `make upgrade` y `make test` (en Windows: `.\make upgrade` y `.\make test`) y mostrame el resultado.

Al final, repasá esta lista y decime si quedó algún punto sin hacer.
