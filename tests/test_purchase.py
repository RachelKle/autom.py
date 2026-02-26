"""
Test Purchase - Pruebas de compra/carrito
"""
import pytest
import logging
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.driver_factory import DriverFactory

logger = logging.getLogger(__name__)


class TestPurchase:
    """Suite de pruebas para compras"""
    
    @pytest.fixture(autouse=True)
    def setup_teardown(self):
        """Setup y teardown de pruebas"""
        self.driver = DriverFactory.create_driver()
        logger.info("=" * 50)
        logger.info("INICIANDO TEST DE COMPRA")
        logger.info("=" * 50)
        yield
        logger.info("=" * 50)
        logger.info("FINALIZANDO TEST DE COMPRA")
        logger.info("=" * 50)
        DriverFactory.quit_driver(self.driver)
    
    def login_standard_user(self):
        """Helper para login de usuario estándar"""
        login_page = LoginPage(self.driver)
        login_page.login_valid_user()
        return InventoryPage(self.driver)
    
    def test_add_single_product_to_cart(self):
        """
        Test: Añadir un único producto al carrito
        Expected: Producto añadido correctamente, badge muestra 1
        """
        inventory = self.login_standard_user()
        
        # Verificar que hay productos disponibles
        assert inventory.get_product_count() > 0, "No hay productos disponibles"
        
        # Añadir producto
        result = inventory.add_product_to_cart("Sauce Labs Backpack")
        assert result, "No se pudo añadir el producto"
        
        # Verificar que el carrito muestra 1 artículo
        cart_count = inventory.get_cart_count()
        assert cart_count == 1, f"Se esperaba 1 artículo, se encontraron {cart_count}"
        logger.info("✓ Test añadir producto único: PASADO")
    
    def test_add_multiple_products_to_cart(self):
        """
        Test: Añadir múltiples productos al carrito
        Expected: Todos los productos se añaden correctamente
        """
        inventory = self.login_standard_user()
        
        products = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt"
        ]
        
        for product in products:
            result = inventory.add_product_to_cart(product)
            assert result, f"No se pudo añadir: {product}"
        
        # Verificar que el carrito muestra 3 artículos
        cart_count = inventory.get_cart_count()
        assert cart_count == 3, f"Se esperaba 3 artículos, se encontraron {cart_count}"
        logger.info("✓ Test añadir múltiples productos: PASADO")
    
    def test_add_product_by_sorting(self):
        """
        Test: Verificar que los productos se cargan correctamente
        Expected: Se pueden recuperar y añadir productos diferentes
        """
        inventory = self.login_standard_user()
        
        # Obtener cantidad inicial
        initial_count = inventory.get_product_count()
        assert initial_count > 0, "No hay productos disponibles"
        
        # Añadir primer producto
        inventory.add_product_to_cart("Sauce Labs Backpack")
        assert inventory.get_cart_count() == 1
        
        # Añadir otro producto
        inventory.add_product_to_cart("Sauce Labs Fleece Jacket")
        assert inventory.get_cart_count() == 2
        
        logger.info("✓ Test productos diferentes: PASADO")
    
    def test_product_availability(self):
        """
        Test: Verificar disponibilidad de productos
        Expected: Los productos están listados correctamente
        """
        inventory = self.login_standard_user()
        
        product_count = inventory.get_product_count()
        assert product_count == 6, f"Se esperaban 6 productos, se encontraron {product_count}"
        logger.info("✓ Test disponibilidad de productos: PASADO")
    
    def test_logout_after_shopping(self):
        """
        Test: Logout después de shopping
        Expected: Usuario se desconecta correctamente
        """
        inventory = self.login_standard_user()
        
        # Añadir un producto
        inventory.add_product_to_cart("Sauce Labs Backpack")
        assert inventory.get_cart_count() == 1
        
        # Logout
        inventory.logout()
        
        # Verificar que se redirige a la página de login
        from pages.login_page import LoginPage
        login_page = LoginPage(self.driver)
        assert login_page.is_login_button_visible(), "No se redirigió a login"
        logger.info("✓ Test logout después de shopping: PASADO")
