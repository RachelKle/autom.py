#!/bin/bash
# Script para ejecutar tests fácilmente en Linux/Mac

set -e

show_help() {
    echo "Uso: ./run_tests.sh [opcion]"
    echo ""
    echo "Opciones:"
    echo "  all          - Ejecutar todos los tests"
    echo "  login        - Ejecutar tests de login"
    echo "  purchase     - Ejecutar tests de compra"
    echo "  verbose      - Ejecutar todos los tests con salida detallada"
    echo "  html         - Generar reporte HTML"
    echo ""
}

if [ $# -eq 0 ]; then
    show_help
    exit 1
fi

case $1 in
    all)
        pytest
        ;;
    login)
        pytest tests/test_login.py -v
        ;;
    purchase)
        pytest tests/test_purchase.py -v
        ;;
    verbose)
        pytest -v -s
        ;;
    html)
        pytest --html=report.html --self-contained-html
        ;;
    *)
        echo "Opción no reconocida: $1"
        show_help
        exit 1
        ;;
esac
