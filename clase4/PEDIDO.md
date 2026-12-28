# Pedido de Marta · Órdenes canceladas

> La semana pasada, revisando los tests, encontramos que una orden cancelada se puede terminar si se llama al método directamente, y entonces genera garantías. Le preguntamos a Marta qué debería pasar.

**Marta respondió:**

> Una orden cancelada no se puede terminar, nunca. Si alguien lo intenta, que el sistema le avise con un mensaje claro y no haga nada.
> Y ya que están: una orden que ya está terminada tampoco se puede terminar de nuevo, porque nos duplica las garantías.

## Qué hacer

1. Pedile al agente el plan con el skill `plan` (sin especificación larga: este pedido es chico).
2. Implementalo con un test por cada caso.
3. Antes de hacer commit, pedí la revisión con el skill **revisar** (lanza el subagente revisor).
4. Corregí lo que marque como bloqueante o importante.
