.PHONY: dev upgrade down logs log test tecnico dev18 test18 skills

dev:
	docker compose up -d
	@echo "Waiting for Odoo to be ready..."
	@until docker compose exec -T odoo curl -sf http://localhost:8069/web/health > /dev/null 2>&1; do \
		sleep 3; \
	done
	docker compose exec -T odoo odoo -d demo --without-demo=all -i servicio_tecnico --stop-after-init
	@echo ""
	@echo "Done! Open http://localhost:8069"
	@echo "Login: admin / admin"

upgrade:
	docker compose exec -T odoo odoo -d demo -u servicio_tecnico --stop-after-init
	docker compose restart odoo

down:
	docker compose down

logs:
	docker compose logs -f odoo

log:
	docker compose logs odoo --since 10m > log.txt
	@echo "Log de los últimos 10 minutos guardado en log.txt"

test:
	docker compose exec -T db dropdb -U odoo --if-exists test
	docker compose exec -T odoo odoo -d test --without-demo=all -i servicio_tecnico --test-enable --test-tags /servicio_tecnico --stop-after-init --http-port 8071 --log-level=test

tecnico:
	docker compose exec -T odoo odoo shell -d demo --no-http < scripts/crear_tecnico.py

dev18:
	docker compose --profile v18 up -d
	@until docker compose exec -T odoo18 curl -sf http://localhost:8069/web/health > /dev/null 2>&1; do sleep 3; done
	docker compose exec -T odoo18 odoo -d dev18 --without-demo=all -i servicio_tecnico --stop-after-init --http-port 8071
	docker compose restart odoo18
	@echo "Odoo 18: http://localhost:8070 (admin / admin)"

test18:
	docker compose exec -T db dropdb -U odoo --if-exists test18
	docker compose exec -T odoo18 odoo -d test18 --without-demo=all -i servicio_tecnico --test-enable --test-tags /servicio_tecnico --stop-after-init --http-port 8071 --log-level=test

skills:
	rm -rf .claude/skills && mkdir -p .claude && cp -r .agents/skills .claude/skills
	@echo "Skills copiados de .agents/skills a .claude/skills"
