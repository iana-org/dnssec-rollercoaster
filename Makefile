all: root.unsigned

container:
	docker build -t ghcr.io/kirei/dnssec-rollercoaster .

root.zone:
	curl -o $@ https://www.internic.net/domain/root.zone

root.anchors: root.signed
	python3 tools/zta.py --input $< --ds $@

test:
	uv run pytest --ruff --ruff-format

lint:
	uv run ruff check

reformat:
	uv run ruff check --select I --fix
	uv run ruff format

clean:
	rm -f root.unsigned root.signed *.json
