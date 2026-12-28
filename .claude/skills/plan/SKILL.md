---
name: plan
description: Escribe un plan de implementación a partir de una especificación en specs/, sin tocar código. Usalo después de aprobar una especificación y antes de programar.
---

# Plan de implementación

1. Leé la especificación que te indiquen (`specs/<nombre>.md`), el `AGENTS.md` y el código del módulo que vas a cambiar.
2. Escribí `specs/<nombre>-plan.md` con:
   - los archivos que vas a crear o modificar y qué cambia en cada uno,
   - los pasos en orden, chicos, de a uno por vez,
   - cómo se cumple cada criterio de aceptación y con qué test se comprueba,
   - las dudas o riesgos que veas en la especificación.
3. En Odoo, revisá que el plan incluya todo lo que un cambio necesita: permisos en `security/ir.model.access.csv`, archivos nuevos en el `data` del `__manifest__.py`, vistas, menús y tests.
4. No implementes nada que esté en "Fuera de alcance".
5. No modifiques ningún otro archivo.

Al terminar, mostrame el plan y esperá mi aprobación antes de escribir código.
