.PHONY: dev upgrade test down logs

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

test:
	@docker compose exec -T db psql -U odoo -d postgres -qc "DROP DATABASE IF EXISTS test_servicio" 
	@docker compose exec -T odoo odoo -d test_servicio -i servicio_tecnico --without-demo=all \
		--test-enable --test-tags /servicio_tecnico --stop-after-init --http-port=8070 2>&1 | tee /tmp/test_servicio.log \
		| grep -E " (ERROR|CRITICAL) |FAIL|tests [0-9.]+s" || true
	@docker compose exec -T db psql -U odoo -d postgres -qc "DROP DATABASE IF EXISTS test_servicio"
	@if grep -qE " (ERROR|CRITICAL) |FAIL:" /tmp/test_servicio.log; then echo "TESTS FALLARON"; exit 1; else echo "TESTS OK"; fi

down:
	docker compose down

logs:
	docker compose logs -f
