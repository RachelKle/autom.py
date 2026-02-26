"""
Conftest - Configuración global de pytest
"""
import pytest
import logging
from utils.driver_factory import DriverFactory

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@pytest.fixture(scope="session")
def setup_logging():
    """Setup del logging al inicio de la sesión de tests"""
    logger.info("=" * 70)
    logger.info("INICIANDO SUITE DE TESTS DE AUTOMATIZACIÓN")
    logger.info("=" * 70)
    yield
    logger.info("=" * 70)
    logger.info("FINALIZANDO SUITE DE TESTS")
    logger.info("=" * 70)


def pytest_configure(config):
    """Hook de pytest para configuración inicial"""
    config.addinivalue_line(
        "markers", "smoke: Pruebas críticas"
    )
    config.addinivalue_line(
        "markers", "regression: Pruebas de regresión"
    )


@pytest.fixture(scope="function")
def driver():
    """Fixture que proporciona un driver para cada test"""
    driver_instance = DriverFactory.create_driver()
    yield driver_instance
    DriverFactory.quit_driver(driver_instance)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook para capturar información de test"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call":
        if rep.passed:
            logger.info(f"✓ {item.name} - PASADO")
        elif rep.failed:
            logger.error(f"✗ {item.name} - FALLIDO")
            logger.error(f"Error: {rep.longrepr}")
