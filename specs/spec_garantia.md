# Especificación · Garantías de repuestos

## Problema
ClimaDemo S.A. registra las garantías de repuestos cambiados en un Excel que se extravía.
Ya tuvieron dos casos en que un cliente reclamó garantía y no pudieron verificarlo.
Necesitan que el sistema guarde las garantías y les avise cuáles vencen este mes para llamar proactivamente a los clientes.

## Quién lo usa
- **Técnico**: carga los meses de garantía en cada línea de repuesto al armar la orden; puede ver y editar garantías pero no borrarlas.
- **Administrador**: puede ver, editar y borrar garantías; también es quien borra órdenes (con la restricción de que no puede borrar una orden que ya tiene garantías).


## Qué tiene que pasar
- Cuando el técnico marca una línea de tipo "repuesto" con meses de garantía > 0 y la orden pasa a "Terminada" (action_terminar), el sistema genera automáticamente un registro de garantía para esa línea.
- Cuando una orden se cancela, no se generan garantías, aunque las líneas tengan meses cargados.
- Cuando no se ingresan meses de garantía (campo vacío o 0), no se genera garantía para esa línea.
- Las líneas de tipo "mano de obra" nunca generan garantía, aunque tengan meses cargados.
- Cada línea de repuesto con garantía genera exactamente un registro de garantía (relación 1 a 1).
- El registro de garantía muestra: cliente, repuesto (descripción de la línea), orden de servicio, fecha de inicio y fecha de vencimiento.
- La fecha de inicio es la fecha en que se ejecuta action_terminar (fecha del día).
- La fecha de vencimiento es fecha de inicio + meses de garantía (calculado en meses completos).
- La lista de garantías tiene un filtro predefinido "Vencen este mes" y permite agrupar por cliente.
- En el formulario de la orden de servicio se puede ver la lista de garantías generadas.
- Los técnicos pueden ver y editar garantías, pero no borrarlas.
- Solo los administradores pueden borrar garantías.
- No se puede borrar una orden de servicio que ya tenga garantías generadas.

## Criterios de aceptación
- [ ] Dado una orden terminada con una línea de repuesto con 6 meses de garantía, cuando se ejecuta action_terminar, entonces se crea un registro de garantía con fecha_inicio = hoy y fecha_vencimiento = hoy + 6 meses.
- [ ] Dado una orden terminada con una línea de mano de obra con meses_garantia = 3, cuando se ejecuta action_terminar, entonces NO se crea ninguna garantía para esa línea.
- [ ] Dado una línea de repuesto con meses_garantia = 0 (o vacío), cuando se ejecuta action_terminar, entonces NO se crea garantía para esa línea.
- [ ] Dado una orden cancelada con líneas de repuesto con garantía, cuando se ejecuta action_cancelar, entonces NO se crean garantías.
- [ ] Dado una orden con dos líneas de repuesto con garantía, cuando se ejecuta action_terminar, entonces se crean exactamente 2 registros de garantía (uno por línea).
- [ ] Dado un registro de garantía existente, cuando un usuario con rol técnico intenta borrarlo, entonces el sistema lo rechaza (AccessError o similar).
- [ ] Dado un registro de garantía existente, cuando un usuario con rol administrador lo borra, entonces el borrado se realiza sin error.
- [ ] Dado una orden con garantías generadas, cuando se intenta borrar la orden, entonces el sistema lo rechaza con un mensaje de error.
- [ ] Dado la vista de lista de garantías, cuando se aplica el filtro "Vencen este mes", entonces solo se muestran garantías cuya fecha_vencimiento cae dentro del mes calendario actual.
- [ ] Dado la vista de formulario de una orden, entonces se puede ver la pestaña/sección con las garantías vinculadas a esa orden.

## Fuera de alcance
- Recordatorios automáticos por email al cliente.
- Certificados de garantía imprimibles (PDF/QWeb).
- Importación del Excel histórico de garantías.
- Garantías en líneas de mano de obra.


## Preguntas al cliente
| Pregunta | Respuesta |
| --- | --- |
| ¿Desde qué fecha arranca la garantía? | Desde el día que se termina la orden (action_terminar). |
| ¿La garantía aplica a todos los ítems o solo a repuestos? | Solo a repuestos ("repuesto"). La mano de obra no tiene garantía. |
| ¿Qué pasa si no se ingresan meses? | Sin meses (0 o vacío) no se genera garantía. |
| ¿Quién carga los meses de garantía? | El técnico, en cada línea de la orden. |
| ¿Qué pasa con las órdenes canceladas? | Las órdenes canceladas no generan garantías. |
| ¿Cuántas garantías por línea? | Una garantía por línea de repuesto. |
| ¿Qué campos muestra el registro de garantía? | Cliente, repuesto (descripción), orden, fecha inicio, fecha vencimiento. |
| ¿Qué filtros y agrupamientos necesita la lista? | Filtro "Vencen este mes"; agrupar por cliente. |
| ¿Los técnicos pueden borrar garantías? | No. Solo los administradores pueden borrar. |
| ¿Se puede borrar una orden con garantías? | No. El sistema debe impedirlo. |

## Datos de ejemplo
- Orden OS/0001 para cliente "Frigorífico Norte", técnico "Juan".
  - Línea 1: Repuesto "Compresor Embraco", 1 unidad, $1200, 12 meses garantía.
  - Línea 2: Repuesto "Filtro deshidratador", 2 unidades, $80, 3 meses garantía.
  - Línea 3: Mano de obra "Instalación", 1 unidad, $200, sin garantía.
- Al terminar la orden el 2026-12-21:
  - Garantía 1: Frigorífico Norte · Compresor Embraco · OS/0001 · inicio 2026-12-21 · vence 2027-12-21.
  - Garantía 2: Frigorífico Norte · Filtro deshidratador · OS/0001 · inicio 2026-12-21 · vence 2027-03-21.
  - No se genera garantía para "Instalación".