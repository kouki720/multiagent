.PHONY: install install-ci lint test ci up down

install:
	pip install -r requirements.txt

install-ci:
	pip install -r requirements-ci.txt

lint:
	ruff check .
	ruff format --check .
	mypy config apps packages sandbox observability

test:
	pytest -q

ci: install-ci lint test

up:
	docker compose up -d

down:
	docker compose down
