.PHONY: run test build up

run:
	uvicorn main:app --reload

test:
	pytest -q

build:
	docker compose build

up:
	docker compose up
