.PHONY: dev test migrate seed logs deploy shell

dev:
	docker compose up --build -d

down:
	docker compose down

test:
	docker compose exec backend pytest -v

cov:
	docker compose exec backend pytest --cov=app --cov-report=term-missing

migrate:
	docker compose exec backend alembic upgrade head

makemigrations:
	docker compose exec backend alembic revision --autogenerate -m "auto"

seed:
	docker compose exec backend python scripts/seed.py

logs:
	docker compose logs -f

deploy:
	docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d

shell:
	docker compose exec backend bash
