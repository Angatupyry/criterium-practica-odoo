---
name: diagnostico
description: Diagnostica un error reportado por un usuario leyendo el log del servidor Odoo. Usalo cuando alguien reporte un error, un comportamiento raro o datos que faltan.
---

# Diagnóstico de un error con el log

1. Leé el reporte que te pasen. Si dice qué usuario lo tuvo, tenelo en cuenta: muchos errores dependen de los permisos.
2. Traé el log del servidor vos mismo, sin pedírmelo:
   - En Linux, Mac o Git Bash: `make log`
   - En Windows (PowerShell): `.\make log`
   Eso guarda los últimos 10 minutos en `log.txt`. Leelo.
3. Buscá líneas `ERROR` y también `WARNING`: hay errores que el código captura y solo deja un aviso.
4. Leé el traceback de abajo hacia arriba y encontrá la primera línea que apunta a un archivo de `servicio_tecnico`.
5. Abrí ese archivo y explicame la causa en palabras simples: qué falla, dónde y por qué.
6. Proponé el arreglo y un test que lo hubiera detectado. No cambies nada todavía.

Si el log no tiene nada relacionado, decímelo y pedime que reproduzca el error otra vez.
