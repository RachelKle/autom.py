"""
Test Login - Pruebas de autenticación
"""
import pytest
import logging
from pages.login_page import LoginPage
from utils.driver_factory import DriverFactory

logger = logging.getLogger(__name__)


class TestLogin:
    """Suite de pruebas para Login"""
    
    @pytest.fixture(autouse=True)
    def setup_teardown(self):
        """Setup y teardown de pruebas"""
        self.driver = DriverFactory.create_driver()
        logger.info("=" * 50)
        logger.info("INICIANDO TEST")
        logger.info("=" * 50)
        yield
        logger.info("=" * 50)
        logger.info("FINALIZANDO TEST")
        logger.info("=" * 50)
        DriverFactory.quit_driver(self.driver)
    
    def test_login_with_valid_credentials(self):
        """
        Test: Login exitoso con credenciales válidas
        Expected: Usuario redirigido a página de inventario
        """
        login_page = LoginPage(self.driver)
        assert login_page.is_login_button_visible(), "Botón de login no visible"
        
        login_page.login_valid_user()
        
        # Esperar a que cargue la página de inventario
        from pages.inventory_page import InventoryPage
        inventory = InventoryPage(self.driver)
        assert inventory.get_product_count() > 0, "No se encontraron productos"
        logger.info("✓ Test login válido: PASADO")
    
    def test_login_with_invalid_username(self):
        """
        Test: Login fallido con usuario inválido
        Expected: Mensaje de error mostrado
        """
        login_page = LoginPage(self.driver)
        login_page.login("invalid_user", "secret_sauce")
        
        assert login_page.is_error_displayed(), "Error no mostrado"
        error_msg = login_page.get_error_message()
        assert "do not match" in error_msg.lower(), "Error message not as expected"
        logger.info("✓ Test usuario inválido: PASADO")
    
    def test_login_with_invalid_password(self):
        """
        Test: Login fallido con contraseña inválida
        Expected: Mensaje de error mostrado
        """
        login_page = LoginPage(self.driver)
        login_page.login("standard_user", "wrong_password")
        
        assert login_page.is_error_displayed(), "Error no mostrado"
        logger.info("✓ Test contraseña inválida: PASADO")
    
    def test_login_with_locked_user(self):
        """
        Test: Intento de login con usuario bloqueado
        Expected: Mensaje indicando que el usuario está bloqueado
        """
        login_page = LoginPage(self.driver)
        login_page.login_locked_user()
        
        assert login_page.is_error_displayed(), "Error no mostrado"
        error_msg = login_page.get_error_message()
        assert "locked" in error_msg.lower(), "Expected locked user error"
        logger.info("✓ Test usuario bloqueado: PASADO")
    
    def test_empty_credentials(self):
        """
        Test: Intento de login sin credenciales
        Expected: Mensaje de error por campo vacío
        """
        login_page = LoginPage(self.driver)
        login_page.click(login_page.LOGIN_BUTTON)
        
        assert login_page.is_error_displayed(), "Error no mostrado"
        logger.info("✓ Test credenciales vacías: PASADO")
