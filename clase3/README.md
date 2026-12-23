# Clase 3 · Calidad, testing y migraciones

En `main` está la versión de referencia del módulo de garantías. Arrancá desde ahí:

```
git checkout main
git stash        # solo si tenés cambios sin commitear
git pull
make down && make dev
```

Abrí http://localhost:8069 (admin / admin) y fijate que aparezca el menú **Servicio Técnico › Garantías**.

## Práctica 1 · Tests desde la especificación
Rama: `git checkout -b tests-<grupo>`
Criterios: `clase3/CRITERIOS.md`. Correr los tests: `make test`.

## Práctica 2 · Diagnóstico con logs
Rama con los reportes de Marta: `git checkout clase3-bugs` y después `make upgrade`.
Los reportes están en `clase3/REPORTES.md` (en esa rama).
Usuario técnico para el reporte 2: `make tecnico` (crea tecnico / tecnico).
Ver el log del servidor: `make logs`, o guardarlo en un archivo:

```
docker compose logs odoo --since 10m > log.txt
```

## Práctica 3 · Migración a Odoo 18
Desde tu rama de la práctica 1: `git checkout -b migracion-18-<grupo>`
Levantar Odoo 18 en http://localhost:8070: `make dev18`. Tests en Odoo 18: `make test18`.
