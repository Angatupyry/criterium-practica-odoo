# Reportes de Marta · ClimaDemo S.A.

> El módulo de garantías está en uso hace una semana. Llegaron tres reportes.
> Esta rama tiene el código tal como está "en producción".

Antes de empezar:

```
git checkout clase3-bugs
make upgrade
make tecnico     # crea el usuario tecnico / tecnico (para el reporte 2)
```

---

## Reporte 1 · "Me sale un error"

> Cuando abro una garantía de la lista, me sale una ventana de error y no puedo ver nada.

## Reporte 2 · "Juan no puede terminar órdenes"

> Juan, uno de nuestros técnicos, no puede terminar las órdenes que tienen repuestos. Le sale un cartel de que no tiene permiso. Yo sí puedo, con mi usuario.

## Reporte 3 · "Faltan garantías y las fechas están mal"

> Ayer un técnico terminó una orden con un compresor de 24 meses de garantía y no apareció ninguna garantía. No dio ningún error.
> Y otra cosa: las garantías nuevas de 12 meses dicen que vencen el mismo día que empiezan.

---

## Cómo trabajar cada reporte

1. **Reproducirlo** en http://localhost:8069, con el usuario que corresponda.
2. **Buscar el log** del momento en que pasó: `docker compose logs odoo --since 5m > log.txt`
3. **Pasarle al agente el reporte y el log**, no solo la descripción (prompt en `PROMPTS.md`).
4. **Arreglarlo y agregar un test** que hubiera detectado el problema.
