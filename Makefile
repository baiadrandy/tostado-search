.PHONY: help setup setup-backend setup-frontend install-backend install-frontend dev dev-backend dev-frontend build test test-backend test-frontend lint format docker-build docker-up docker-down clean

help:
	@echo "Flynn's Device Management Search - Development Commands"
	@echo "====================================="
	@echo ""
	@echo "Setup:"
	@echo "  make setup              - Complete setup (backend + frontend)"
	@echo "  make setup-backend      - Setup backend only"
	@echo "  make setup-frontend     - Setup frontend only"
	@echo ""
	@echo "Development:"
	@echo "  make dev                - Run both backend and frontend"
	@echo "  make dev-backend        - Run backend only"
	@echo "  make dev-frontend       - Run frontend only"
	@echo ""
	@echo "Build & Deploy:"
	@echo "  make build              - Build frontend for production"
	@echo "  make docker-build       - Build Docker images"
	@echo "  make docker-up          - Start Docker containers"
	@echo "  make docker-down        - Stop Docker containers"
	@echo ""
	@echo "Testing & Quality:"
	@echo "  make test               - Run all tests"
	@echo "  make test-backend       - Run backend tests"
	@echo "  make test-frontend      - Run frontend tests"
	@echo "  make lint               - Run linters"
	@echo "  make format             - Format code"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean              - Clean build artifacts"
	@echo ""

# Setup
setup: setup-backend setup-frontend
	@echo "✅ Setup complete! Run 'make dev' to start development"

setup-backend:
	@echo "Setting up backend..."
	cd backend && python -m venv venv
	. backend/venv/bin/activate && pip install --upgrade pip
	. backend/venv/bin/activate && pip install -r backend/requirements.txt -r backend/requirements-dev.txt
	@echo "✅ Backend setup complete"

setup-frontend:
	@echo "Setting up frontend..."
	cd frontend && npm install
	@echo "✅ Frontend setup complete"

install-backend:
	. backend/venv/bin/activate && pip install -r backend/requirements.txt

install-frontend:
	cd frontend && npm install

# Development
dev:
	@echo "🚀 Starting Flynn's Device Search (development mode)"
	@echo "Backend: http://localhost:8000"
	@echo "Frontend: http://localhost:3000"
	@echo "API Docs: http://localhost:8000/docs"
	@echo ""
	@echo "Note: This starts both services in the background."
	@echo "Run 'make docker-up' for Docker Compose setup instead."

dev-backend:
	@echo "🚀 Starting backend (development mode)"
	. backend/venv/bin/activate && cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

dev-frontend:
	@echo "🚀 Starting frontend (development mode)"
	cd frontend && npm run dev

# Build
build:
	@echo "🔨 Building frontend for production..."
	cd frontend && npm run build
	@echo "✅ Build complete! Output in frontend/dist"

docker-build:
	@echo "🐳 Building Docker images..."
	docker-compose build
	@echo "✅ Docker build complete"

docker-up:
	@echo "🚀 Starting Docker containers..."
	docker-compose up -d
	@echo "✅ Services running!"
	@echo "Frontend: http://localhost:3000"
	@echo "Backend API: http://localhost:8000"
	@echo "API Docs: http://localhost:8000/docs"

docker-down:
	@echo "⛔ Stopping Docker containers..."
	docker-compose down
	@echo "✅ Services stopped"

# Testing
test: test-backend test-frontend

test-backend:
	@echo "🧪 Running backend tests..."
	. backend/venv/bin/activate && cd backend && pytest -v

test-frontend:
	@echo "🧪 Running frontend tests..."
	cd frontend && npm test -- --run

# Code Quality
lint:
	@echo "🔍 Running linters..."
	. backend/venv/bin/activate && cd backend && black --check app tests
	. backend/venv/bin/activate && cd backend && flake8 app tests
	. backend/venv/bin/activate && cd backend && mypy app
	cd frontend && npm run lint

format:
	@echo "✨ Formatting code..."
	. backend/venv/bin/activate && cd backend && black app tests
	. backend/venv/bin/activate && cd backend && isort app tests
	cd frontend && npm run format

# Cleanup
clean:
	@echo "🧹 Cleaning up..."
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -delete
	find . -type d -name '.pytest_cache' -delete
	find . -type d -name '.mypy_cache' -delete
	find . -type d -name 'dist' -delete
	find . -type d -name 'build' -delete
	find . -type d -name '.next' -delete
	rm -rf backend/.coverage backend/htmlcov
	@echo "✅ Cleanup complete"

# Helper targets
create-env:
	@echo "Creating .env file..."
	cp backend/.env.example .env
	@echo "✅ .env created. Please edit with your credentials."

show-logs:
	docker-compose logs -f

backend-shell:
	. backend/venv/bin/activate && python -i

api-docs:
	@echo "Opening API documentation..."
	@if command -v open > /dev/null; then open http://localhost:8000/docs; else echo "Visit: http://localhost:8000/docs"; fi

.DEFAULT_GOAL := help
