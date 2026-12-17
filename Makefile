.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1334 demo
grafico:
	./bin/ara1334 grafico assets/grafico.svg
serve:
	./bin/ara1334 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1334 grafico /tmp/ara1334-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1334-grafico-check.svg
	./bin/ara1334 demo > /dev/null
	./bin/ara1334 create exemplo/projeto.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
