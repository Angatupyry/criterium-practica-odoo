# Repositorio de práctica · Ciclo de Desarrollo con IA

Módulo `servicio_tecnico` para Odoo 17: órdenes de servicio técnico con líneas de mano de obra y repuestos.

Se usa en las prácticas del curso. Funciona con cualquier agente de código dentro de VS Code: Codex, Claude Code, Cursor o el que tengas.

## Antes de la clase

1. Cloná este repositorio y abrilo en VS Code (o Cursor):
   `git clone https://github.com/Angatupyry/criterium-practica-odoo.git`
2. Abrí tu agente de código y verificá que puede leer los archivos del proyecto.
3. No hace falta tener Odoo levantado para la clase 1.

## Estructura

```
servicio_tecnico/
  __manifest__.py
  models/        modelos Python (orden y líneas)
  views/         vistas XML y menús
  security/      permisos de acceso
  data/          secuencia de numeración
  tests/         tests del módulo
plantillas/      plantilla de AGENTS.md para completar en clase
```

## Clase 2 · Del requerimiento al módulo

Antes de la clase, actualizá tu copia:

```
git checkout main
git stash        # solo si tenés cambios sin commitear
git pull
```

El requerimiento del cliente está en `clase2/REQUERIMIENTO.md` y la plantilla de especificación en `specs/PLANTILLA_SPEC.md`.
Si no tenés el AGENTS.md de la clase 1, volvé a armarlo con la plantilla o con el atajo de `PROMPTS.md`.

Nota: en `main` ya está corregido el bug del total de la clase 1.

## Clase 3 · Calidad, testing y migraciones

Instrucciones en `clase3/README.md`. En `main` ya está la versión de referencia del módulo de garantías.
Comandos nuevos: `make test`, `make tecnico`, `make dev18`, `make test18`.

## Clase 5 · Flujo de equipo e integración continua

Todo está en `clase5/README.md`. El CI está en `.github/workflows/tests.yml` y la plantilla de PR en `.github/pull_request_template.md`.

## Si usás Windows

No hace falta instalar `make` ni WSL: el repo trae `make.cmd`, que hace lo mismo que el Makefile.
Solo necesitás Docker Desktop abierto y Git.

| En el material dice | En PowerShell | En CMD |
| --- | --- | --- |
| `make dev` | `.\make dev` | `make dev` |
| `make test` | `.\make test` | `make test` |
| `make upgrade`, `make tecnico`, `make dev18`, … | `.\make <comando>` | `make <comando>` |

Para guardar el log y pasárselo al agente: `.\make log` (lo guarda en `log.txt`).
