# Makefile para gestionar tareas comunes

.PHONY: help install test test-verbose test-login test-purchase clean lint format

help:
	@echo "Comandos disponibles:"
	@echo "  make install          - Instalar dependencias"
	@echo "  make test             - Ejecutar todos los tests"
	@echo "  make test-verbose     - Ejecutar tests con salida detallada"
	@echo "  make test-login       - Ejecutar solo tests de login"
	@echo "  make test-purchase    - Ejecutar solo tests de compra"
	@echo "  make clean            - Limpiar archivos generados"
	@echo "  make lint             - Verificar código (pylint)"
	@echo "  make format           - Formatear código (black)"
	@echo "  make setup            - Setup completo (install + clean)"

setup: install clean
	@echo "✓ Framework configurado"

install:
	pip install -r requirements.txt
	@echo "✓ Dependencias instaladas"

test:
	pytest

test-verbose:
	pytest -v -s

test-login:
	pytest tests/test_login.py -v

test-purchase:
	pytest tests/test_purchase.py -v

test-html:
	pytest --html=report.html --self-contained-html

lint:
	pylint pages tests utils

format:
	black pages tests utils

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage
	@echo "✓ Archivos limpios"
