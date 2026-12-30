@echo off
rem Version para Windows del Makefile. Uso:
rem   En PowerShell:  .\make dev
rem   En CMD:         make dev
setlocal
set "OBJ=%~1"
if /i "%OBJ%"=="dev" goto dev
if /i "%OBJ%"=="upgrade" goto upgrade
if /i "%OBJ%"=="down" goto down
if /i "%OBJ%"=="logs" goto logs
if /i "%OBJ%"=="log" goto log
if /i "%OBJ%"=="test" goto test
if /i "%OBJ%"=="tecnico" goto tecnico
if /i "%OBJ%"=="dev18" goto dev18
if /i "%OBJ%"=="test18" goto test18
if /i "%OBJ%"=="skills" goto skills
goto ayuda

:dev
docker compose up -d || goto fin
echo Esperando a que Odoo arranque...
:espera17
docker compose exec -T odoo curl -sf http://localhost:8069/web/health >nul 2>&1 && goto listo17
ping -n 4 127.0.0.1 >nul
goto espera17
:listo17
docker compose exec -T odoo odoo -d demo --without-demo=all -i servicio_tecnico --stop-after-init
echo.
echo Listo: http://localhost:8069  (admin / admin)
goto fin

:upgrade
docker compose exec -T odoo odoo -d demo -u servicio_tecnico --stop-after-init
docker compose restart odoo
goto fin

:down
docker compose down
goto fin

:logs
docker compose logs -f odoo
goto fin

:log
docker compose logs odoo --since 10m > log.txt
echo Log de los ultimos 10 minutos guardado en log.txt
goto fin

:test
docker compose exec -T db dropdb -U odoo --if-exists test
docker compose exec -T odoo odoo -d test --without-demo=all -i servicio_tecnico --test-enable --test-tags /servicio_tecnico --stop-after-init --http-port 8071 --log-level=test
goto fin

:tecnico
docker compose exec -T odoo odoo shell -d demo --no-http < scripts\crear_tecnico.py
goto fin

:dev18
docker compose --profile v18 up -d || goto fin
echo Esperando a que Odoo 18 arranque...
:espera18
docker compose exec -T odoo18 curl -sf http://localhost:8069/web/health >nul 2>&1 && goto listo18
ping -n 4 127.0.0.1 >nul
goto espera18
:listo18
docker compose exec -T odoo18 odoo -d dev18 --without-demo=all -i servicio_tecnico --stop-after-init --http-port 8071
docker compose restart odoo18
echo Odoo 18: http://localhost:8070  (admin / admin)
goto fin

:test18
docker compose exec -T db dropdb -U odoo --if-exists test18
docker compose exec -T odoo18 odoo -d test18 --without-demo=all -i servicio_tecnico --test-enable --test-tags /servicio_tecnico --stop-after-init --http-port 8071 --log-level=test
goto fin

:skills
if exist .claude\skills rmdir /s /q .claude\skills
xcopy /e /i /y .agents\skills .claude\skills >nul
echo Skills copiados de .agents\skills a .claude\skills
goto fin

:ayuda
echo Uso: make [dev ^| upgrade ^| down ^| logs ^| log ^| test ^| tecnico ^| dev18 ^| test18 ^| skills]
echo En PowerShell escribi .\make en lugar de make.

:fin
endlocal
