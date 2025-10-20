.PHONY: setup run fmt clean

setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt || (.\.venv\Scripts\activate && pip install -r requirements.txt)

run:
	. .venv/bin/activate 2>/dev/null || .venv\Scripts\activate && python main.py "Who created BERT and when was it released?"

fmt:
	@echo "Add black/ruff if desired."

clean:
	rm -rf .venv __pycache__ *.pyc *.pyo