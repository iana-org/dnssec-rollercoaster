IMAGE=	ghcr.io/iana-org/dnssec-rollercoaster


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
