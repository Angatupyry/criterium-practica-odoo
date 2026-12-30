# Especificación · Garantías de repuestos

## Problema
Cuando ClimaDemo cambia un repuesto, el cliente queda con garantía, pero hoy se anota en un Excel y se pierde. Ya pasaron dos casos en que un cliente reclamó y no se pudo saber si le correspondía la garantía.

## Quién lo usa
- Jefa de Servicio (Marta): consulta qué garantías vencen este mes y llama a los clientes antes de que se venzan.
- Técnico: registra los repuestos que cambia; puede ver las garantías pero no borrarlas.

## Qué tiene que pasar
- Cuando se cambia un repuesto en una orden de servicio, el sistema guarda una garantía para ese repuesto.
- Cada repuesto tiene su propia duración de garantía (por ejemplo, compresor 12 meses, filtro 3 meses, placa electrónica 6 meses).
- Cada garantía muestra de qué cliente es, qué repuesto cubre, desde cuándo y hasta cuándo.
- El sistema permite ver las garantías que vencen este mes, para llamar a los clientes antes del vencimiento.
- Ante un reclamo, se puede consultar si el cliente tiene una garantía vigente para ese repuesto.
- Los técnicos pueden ver las garantías, pero no pueden borrarlas.

## Criterios de aceptación
- [ ] Dado una orden con un compresor cambiado el 15/01/2026, cuando se guarda la garantía, entonces vence el 15/01/2027.
- [ ] Dado una orden con un filtro (3 meses) y una placa electrónica (6 meses) cambiados el mismo día, cuando se guardan las garantías, entonces cada una tiene su propia fecha de vencimiento.
- [ ] Dado garantías que vencen en distintos meses, cuando Marta pide ver las que vencen este mes, entonces ve solo las del mes en curso.
- [ ] Dado un cliente con un compresor en garantía vigente, cuando se consulta su garantía, entonces se ve el repuesto y la fecha de vencimiento.
- [ ] Dado un técnico con su usuario, cuando intenta borrar una garantía, entonces no puede y la garantía sigue existiendo.
- [ ] Dado un técnico con su usuario, cuando abre una garantía, entonces puede verla.

## Fuera de alcance
- Reemplazar o migrar el Excel actual con las garantías ya existentes (el correo no lo pide).
- Avisos automáticos o llamadas a los clientes: Marta llama ella misma, el sistema solo muestra las que vencen.

## Preguntas al cliente
| Pregunta | Respuesta |
| --- | --- |
| ¿La garantía empieza el día que se cambia el repuesto o el día que se termina la orden? | |
| ¿Quién define cuántos meses dura la garantía de cada repuesto, y dónde se cambia esa duración si cambia la política? | |
| ¿Hay una lista fija de repuestos con su duración, o se carga caso por caso? | |
| ¿Qué pasa con repuestos sin garantía (duración cero)? ¿Se registra algo? | |
| ¿Qué persona puede crear o modificar una garantía: el técnico, solo la jefa, ambos? | |
| ¿Si una orden se cancela, las garantías de sus repuestos se anulan? | |
| ¿Marta puede borrar garantías, o nadie? | |
| ¿"Vencen este mes" incluye las que ya vencieron antes dentro del mismo mes, o solo desde hoy? | |
| ¿Hay que cargar las garantías que hoy están en el Excel? | |
| ¿Si se cambia dos veces el mismo repuesto al mismo cliente, las garantías anteriores quedan o se reemplazan? | |

## Datos de ejemplo
- Cliente: Cliente Demo S.A.
- Orden con tres repuestos cambiados el 10/03/2026: compresor (12 meses), filtro (3 meses), placa electrónica (6 meses).
- Vencimientos esperados: compresor 10/03/2027, filtro 10/06/2026, placa electrónica 10/09/2026.
- En junio de 2026, Marta ve solo la garantía del filtro como "vence este mes".
