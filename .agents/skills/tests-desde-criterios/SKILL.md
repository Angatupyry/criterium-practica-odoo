---
name: tests-desde-criterios
description: Escribe tests de Odoo a partir de los criterios de aceptación de una especificación. Usalo cuando haya una especificación o una lista de criterios aprobada y falten tests que la cubran.
---

# Tests desde criterios de aceptación

1. Leé la especificación o la lista de criterios que te indiquen.
2. Revisá los tests que ya existen en `tests/` y decime qué criterios ya están cubiertos.
3. Escribí un test de Odoo (`TransactionCase`) por cada criterio que no tenga uno, con un nombre que diga qué criterio prueba.
4. Si un criterio habla de permisos, creá el usuario dentro del test y usá `with_user`.
5. Importá el archivo nuevo en `tests/__init__.py`.
6. No cambies el código del módulo: solo tests.
7. Corré `make test` (en Windows: `.\make test`) y mostrame qué pasa y qué falla.
