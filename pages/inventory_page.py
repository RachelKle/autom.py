"""
Inventory Page - Página de productos
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)


class InventoryPage(BasePage):
    """Página de inventario/productos"""
    
    # Locadores
    PRODUCTS_CONTAINER = (By.CLASS_NAME, "inventory_list")
    PRODUCT_ITEM = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTON = (By.XPATH, "//button[contains(text(), 'Add to cart')]")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    
    def __init__(self, driver):
        """Inicializa la página de inventario"""
        super().__init__(driver)
    
    def get_product_count(self):
        """Obtiene la cantidad de productos en la página"""
        try:
            products = self.driver.find_elements(*self.PRODUCT_ITEM)
            logger.info(f"Productos encontrados: {len(products)}")
            return len(products)
        except Exception as e:
            logger.error(f"Error al contar productos: {e}")
            return 0
    
    def get_product_by_name(self, product_name):
        """
        Obtiene un producto por nombre
        
        Args:
            product_name (str): Nombre del producto
            
        Returns:
            dict: Información del producto
        """
        try:
            products = self.driver.find_elements(*self.PRODUCT_NAME)
            for product in products:
                if product_name.lower() in product.text.lower():
                    logger.info(f"Producto encontrado: {product_name}")
                    return {
                        'name': product.text,
                        'element': product
                    }
            logger.warning(f"Producto no encontrado: {product_name}")
            return None
        except Exception as e:
            logger.error(f"Error al buscar producto: {e}")
            return None
    
    def add_product_to_cart(self, product_name):
        """
        Añade un producto al carrito
        
        Args:
            product_name (str): Nombre del producto
        """
        try:
            product = self.get_product_by_name(product_name)
            if product:
                # Buscar el botón "Add to cart" del producto específico
                parent = product['element'].find_element(By.XPATH, "./ancestor::div[@class='inventory_item']")
                button = parent.find_element(By.XPATH, ".//button[contains(text(), 'Add to cart')]")
                button.click()
                logger.info(f"Producto añadido al carrito: {product_name}")
                return True
            return False
        except Exception as e:
            logger.error(f"Error al añadir producto: {e}")
            return False
    
    def go_to_cart(self):
        """Navega al carrito"""
        try:
            self.click(self.CART_LINK)
            logger.info("Navegando al carrito")
        except Exception as e:
            logger.error(f"Error al ir al carrito: {e}")
    
    def get_cart_count(self):
        """Obtiene la cantidad de artículos en el carrito"""
        try:
            if self.is_element_displayed(self.CART_BADGE, timeout=2):
                count = self.get_text(self.CART_BADGE)
                return int(count)
            return 0
        except Exception as e:
            logger.error(f"Error al obtener carrito: {e}")
            return 0
    
    def logout(self):
        """Realiza logout"""
        try:
            self.click(self.MENU_BUTTON)
            self.click(self.LOGOUT_LINK)
            logger.info("Logout realizado")
        except Exception as e:
            logger.error(f"Error al hacer logout: {e}")
