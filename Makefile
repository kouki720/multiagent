.PHONY: install lint test up down

install:
	pip install -r requirements.txt

lint:
	ruff check .
	ruff format --check .

test:
	pytest -q

up:
	docker compose up -d

down:
	docker compose down