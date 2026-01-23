IMAGE=	ghcr.io/kirei/dnssec-rollercoaster-dev:latest


all:

container:
	docker build -t $(IMAGE) .

test:
	uv run pytest --ruff --ruff-format

lint:
	uv run ruff check

reformat:
	uv run ruff check --select I --fix
	uv run ruff format
