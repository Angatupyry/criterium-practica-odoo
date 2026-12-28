---
name: revisar
description: Revisa los cambios de la rama actual contra main, el AGENTS.md y la especificación, usando un subagente revisor con contexto limpio. Usalo antes de hacer commit o de abrir un pull request.
---

# Revisión de los cambios

La revisión la tiene que hacer alguien que no escribió el código.

1. **Si podés lanzar subagentes,** lanzá uno nuevo para la revisión, con las instrucciones de `.claude/agents/revisor.md`. Si tu herramienta tiene un agente llamado "revisor", usá ese. No le pases lo que hablamos en esta conversación: que revise solo a partir del código.
2. **Si no podés lanzar subagentes,** hacé vos la revisión siguiendo las instrucciones de `.claude/agents/revisor.md`, como si vieras el código por primera vez, y avisame que no fue con un subagente.
3. No modifiques ningún archivo durante la revisión.

Al terminar, mostrame el resultado tal como lo devolvió el revisor: una lista por gravedad (**bloqueante**, **importante**, **sugerencia**), con archivo y línea. Después decime cuáles recomendás corregir y esperá mi decisión.
