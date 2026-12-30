# Clase 5 · Flujo de equipo e integración continua

Primero `git checkout main` y `git pull`.

## Práctica 1 · CI y pull request (la muestra el docente)

El repo tiene un workflow de GitHub Actions en `.github/workflows/tests.yml`: en cada pull request levanta Odoo, instala `servicio_tecnico` y corre sus tests. Si un test falla, el PR queda en rojo.

Vamos a ver juntos:

1. Un PR con un cambio que rompe un test: el CI queda en rojo y dice cuál.
2. El agente encuentra y arregla el problema con `make test`. Se sube el arreglo y el CI queda en verde.
3. La protección de la rama `main`: no se mergea sin CI en verde y sin la aprobación de una persona.

## Práctica 2 · Antes de abrir el PR

Cada uno en su máquina, sin GitHub. Usá la rama donde arreglaste el error de Marta en la clase 4 (o, si no la tenés, `git checkout clase4-bug` y pedile al agente el arreglo con un test).

1. Pedí la revisión con el skill **revisar** y corregí lo importante.
2. Pedile al agente que complete la plantilla de `.github/pull_request_template.md` para tu cambio, en un archivo `pr.md`.
3. Leé `pr.md` como si fueras quien revisa: ¿se entiende qué cambió y cómo se probó?

## Práctica 3 · El AGENTS.md del equipo

En grupo: armen el AGENTS.md que usarían en los proyectos reales de Criterium, no en este repo de práctica. Partan de lo que aprendieron en las 5 clases. Tiene que tener, como mínimo:

- Versión de Odoo y estructura de los módulos.
- Convenciones de código y de nombres.
- Cómo se levanta, se actualiza y se prueba (los comandos que el agente puede correr solo).
- Reglas de negocio que no se tocan sin preguntar.
- Qué tiene que traer un PR: spec o pedido, tests, revisión con IA y aprobación humana.
- Qué no hacer: datos de clientes, claves y comandos destructivos.

Guárdenlo como `plantillas/AGENTS.criterium.md` en su rama y compártanlo al final.
