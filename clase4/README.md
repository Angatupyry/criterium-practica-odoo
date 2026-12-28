# Clase 4 · Extender el agente de código

Actualizá tu copia antes de empezar:

```
git checkout main
git stash        # solo si tenés cambios sin commitear
git pull
make dev         # en Windows: .\make dev
```

## Lo que hay en el repo para esta clase

| Carpeta | Qué es | Quién lo lee |
| --- | --- | --- |
| `.agents/skills/` | Skills del equipo (`SKILL.md`), incluido `revisar` | Codex, Cursor, Copilot |
| `.claude/skills/` | Copia de los mismos skills | Claude Code (también Cursor y Copilot) |
| `.claude/agents/revisor.md` | Subagente revisor | Claude Code y Cursor |
| `.github/agents/revisor.agent.md` | El mismo revisor | Copilot |

Si cambiás o agregás un skill en `.agents/skills/`, corré `make skills` (Windows: `.\make skills`) para copiarlo a `.claude/skills/`.

## Práctica 1 · Skills del equipo
Probá los skills que ya están y creá uno nuevo a partir de un prompt del curso que hayas repetido.

## Práctica 2 · Herramientas propias para el agente
Marta reportó un error nuevo: está en `clase4/REPORTE.md`, con los pasos. Rama: `git checkout clase4-bug` y `make upgrade`. Sumá la sección "Herramientas que podés usar" de `plantillas/AGENTS.template.md` a tu `AGENTS.md` y compará cómo trabaja el agente con y sin ella.

## Práctica 3 · Subagente revisor
Rama nueva desde main: `git checkout -b revisor-<grupo>`. El pedido está en `clase4/PEDIDO.md`. Para la revisión: "usá el skill revisar".
