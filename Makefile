.PHONY: dev down logs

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

down:
	docker compose down

logs:
	docker compose logs -f
