COMPOSE := docker compose --profile core

.PHONY: up down check

up:
	$(COMPOSE) up -d --build --wait

down:
	$(COMPOSE) down

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy services platform
