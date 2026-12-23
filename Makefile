SHELL := /bin/bash
.SHELLFLAGS := -o pipefail -c
.PHONY: dev upgrade down logs test test-raw tecnico dev18 test18

dev:
	docker compose up -d
	@echo "Waiting for Odoo to be ready..."
	@until docker compose exec -T odoo curl -sf http://localhost:8069/web/health > /dev/null 2>&1; do \
		sleep 3; \
	done
	docker compose exec -T odoo odoo -d dev --without-demo=all -i servicio_tecnico --stop-after-init
	@echo ""
	@echo "Done! Open http://localhost:8069"
	@echo "Login: admin / admin"

upgrade:
	docker compose exec -T odoo odoo -d dev -u servicio_tecnico --stop-after-init
	docker compose restart odoo

down:
	docker compose down

logs:
	docker compose logs -f

test:
	docker compose exec -T db dropdb -U odoo --if-exists test
	docker compose exec -T odoo odoo -d test --without-demo=all -i servicio_tecnico --test-enable --test-tags /servicio_tecnico --stop-after-init --http-port 8071 --log-level=test 2>&1 | tee /tmp/odoo_test.log | awk -f scripts/colorize_tests.awk

test-raw:
	docker compose exec -T db dropdb -U odoo --if-exists test
	docker compose exec -T odoo odoo -d test --without-demo=all -i servicio_tecnico --test-enable --test-tags /servicio_tecnico --stop-after-init --http-port 8071 --log-level=test

tecnico:
	printf "env['res.users'].create({'name': 'Juan (técnico)', 'login': 'tecnico', 'password': 'tecnico', 'groups_id': [(6, 0, [env.ref('base.group_user').id])]})\nenv.cr.commit()\n" | docker compose exec -T odoo odoo shell -d dev --no-http
	@echo "Usuario creado: tecnico / tecnico"

dev18:
	docker compose --profile v18 up -d
	@until docker compose exec -T odoo18 curl -sf http://localhost:8069/web/health > /dev/null 2>&1; do sleep 3; done
	docker compose exec -T odoo18 odoo -d dev18 --without-demo=all -i servicio_tecnico --stop-after-init --http-port 8071
	docker compose restart odoo18
	@echo "Odoo 18: http://localhost:8070 (admin / admin)"

test18:
	docker compose exec -T db dropdb -U odoo --if-exists test18
	docker compose exec -T odoo18 odoo -d test18 --without-demo=all -i servicio_tecnico --test-enable --test-tags /servicio_tecnico --stop-after-init --http-port 8071 --log-level=test
