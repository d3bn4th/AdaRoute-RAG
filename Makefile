.PHONY: help install install-dev run test lint clean docker-build docker-up docker-down venv

help:
	@echo "Available commands:"
	@echo "  make venv       - Create virtual environment"
	@echo "  make install    - Install dependencies"
	@echo "  make install-dev - Install with dev dependencies"
	@echo "  make run        - Run the API server"
	@echo "  make test       - Run all tests with coverage"
	@echo "  make test-quick - Run tests quickly (no coverage)"
	@echo "  make test-api   - Run API integration tests only"
	@echo "  make lint       - Run linter (stub for future)"
	@echo "  make clean      - Clean temporary files"
	@echo "  make docker-build - Build Docker image"
	@echo "  make docker-up  - Start Docker containers"
	@echo "  make docker-down - Stop Docker containers"

venv:
	@if [ ! -d "venv" ]; then \
		echo "Creating virtual environment..."; \
		python3 -m venv venv; \
		echo "Virtual environment created. Activate it with: source venv/bin/activate"; \
	else \
		echo "Virtual environment already exists"; \
	fi

install:
	python3 -m pip install --upgrade pip
	python3 -m pip install -r requirements.txt
	mkdir -p logs

install-dev: install
	python3 -m pip install pytest pytest-cov

run:
	@if [ -d "venv" ]; then \
		echo "Using virtual environment..."; \
		PYTHONPATH=. venv/bin/uvicorn adaroute_rag.src.api.main:app --reload --host 0.0.0.0 --port 8000; \
	else \
		echo "Using system Python..."; \
		PYTHONPATH=. python3 -m uvicorn adaroute_rag.src.api.main:app --reload --host 0.0.0.0 --port 8000; \
	fi

test:
	@if [ -d "venv" ]; then \
		PYTHONPATH=. venv/bin/pytest -v --cov=adaroute_rag --cov-report=term-missing; \
	else \
		PYTHONPATH=. python3 -m pytest -v --cov=adaroute_rag --cov-report=term-missing; \
	fi

test-quick:
	@echo "Running quick tests..."
	@PYTHONPATH=. python3 -m pytest tests/ -v --tb=short -q

test-api:
	@echo "Testing API endpoints..."
	@PYTHONPATH=. python3 -m pytest tests/test_query_endpoint_simple_flow.py -v

lint:
	@echo "Linting not yet implemented"

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -r {} +
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov

docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

