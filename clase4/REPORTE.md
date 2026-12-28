# Reporte de Marta (ClimaDemo S.A.)

> Hola. Desde la actualización de la semana pasada, a veces no puedo terminar las órdenes: aprieto **Terminar** y me sale un error raro. Ayer me pasó con una de Ferretería Sosa. Con otras órdenes anda bien, y no sé qué tienen de distinto. ¿Lo pueden revisar? Tengo varias órdenes trabadas.

## Cómo trabajarlo

1. `git checkout clase4-bug` y `make upgrade` (Windows: `.\make upgrade`).
2. Reproducilo en `http://localhost:8069`: creá una orden con un repuesto, **Iniciar** y **Terminar**. Probá con distintas órdenes hasta que salga el error.
3. Pedile al agente la causa: primero sin la sección de herramientas en el AGENTS.md, después con ella, en una sesión nueva.
4. Pedí el arreglo con un test que reproduzca el error. Corré `make test` y fijate que el test falle sin el arreglo y pase con él.
5. Antes del commit, pedí la revisión con el skill **revisar**.
