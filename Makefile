COMPOSE := docker compose --profile core
DEPLOY_CONTEXT ?= vm

.PHONY: up down check deploy-vm

up:
	$(COMPOSE) up -d --build --wait

down:
	$(COMPOSE) down

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy services platform

deploy-vm:
	docker --context $(DEPLOY_CONTEXT) compose --profile core up -d --build --wait
