.PHONY: help install install-dev test test-cov lint format type-check clean build demo

help:
	@echo "traceback.ai - Development Commands"
	@echo ""
	@echo "  make install      Install package in development mode"
	@echo "  make install-dev  Install with development dependencies"
	@echo "  make test         Run tests"
	@echo "  make test-cov     Run tests with coverage report"
	@echo "  make lint         Run flake8 linter"
	@echo "  make format       Format code with black"
	@echo "  make type-check   Run mypy type checker"
	@echo "  make clean        Remove build artifacts"
	@echo "  make build        Build distribution packages"
	@echo "  make demo         Run interactive demo"
	@echo "  make check-all    Run all checks (format, lint, type, test)"
	@echo ""

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"

test:
	pytest

test-cov:
	pytest --cov=traceback_ai --cov-report=html --cov-report=term-missing
	@echo ""
	@echo "Coverage report generated in htmlcov/index.html"

lint:
	flake8 traceback_ai/ --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 traceback_ai/ --count --exit-zero --max-complexity=10 --max-line-length=100 --statistics

format:
	black traceback_ai/ tests/ examples/

format-check:
	black --check traceback_ai/ tests/ examples/

type-check:
	mypy traceback_ai/ --ignore-missing-imports

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .mypy_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build

demo:
	python demo.py

check-all: format-check lint type-check test
	@echo ""
	@echo "✅ All checks passed!"

# Example runs
example-simple:
	python examples/simple_error.py

example-type:
	python examples/type_error.py

example-complex:
	python examples/complex_error.py

# Release helpers
check-release:
	python -m build
	twine check dist/*

upload-test:
	twine upload --repository testpypi dist/*

upload:
	twine upload dist/*
