# Script para ejecutar tests fácilmente

@echo off
REM Script para ejecutar tests en Windows

if "%1%"=="" (
    echo Uso: run_tests.bat [opcion]
    echo.
    echo Opciones:
    echo   all          - Ejecutar todos los tests
    echo   login        - Ejecutar tests de login
    echo   purchase     - Ejecutar tests de compra
    echo   verbose      - Ejecutar todos los tests con salida detallada
    echo   html         - Generar reporte HTML
    echo.
    exit /b 1
)

if "%1%"=="all" (
    pytest
) else if "%1%"=="login" (
    pytest tests/test_login.py -v
) else if "%1%"=="purchase" (
    pytest tests/test_purchase.py -v
) else if "%1%"=="verbose" (
    pytest -v -s
) else if "%1%"=="html" (
    pytest --html=report.html --self-contained-html
) else (
    echo Opción no reconocida: %1%
    exit /b 1
)
