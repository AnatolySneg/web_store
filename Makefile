COMPOSE := docker compose --profile core
DEPLOY_CONTEXT ?= vm
REMOTE_COMPOSE = docker --context $(DEPLOY_CONTEXT) compose --profile core

.PHONY: up down check deploy-vm down-vm

up:
	$(COMPOSE) up -d --build --wait

down:
	$(COMPOSE) down

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy services platform

deploy-vm:
	$(REMOTE_COMPOSE) up -d --build --wait

down-vm:
	$(REMOTE_COMPOSE) down
