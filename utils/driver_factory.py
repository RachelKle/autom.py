"""
Driver Factory - Gestiona la creación y configuración del WebDriver
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DriverFactory:
    """Patrón Factory para crear instancias de WebDriver"""
    
    @staticmethod
    def create_driver(browser="chrome", headless=False):
        """
        Crea una instancia del WebDriver
        
        Args:
            browser (str): Tipo de navegador ('chrome', 'firefox')
            headless (bool): Ejecutar en modo headless
            
        Returns:
            WebDriver: Instancia del driver
        """
        try:
            if browser.lower() == "chrome":
                options = Options()
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-dev-shm-usage")
                options.add_argument("--disable-blink-features=AutomationControlled")
                options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
                
                if headless:
                    options.add_argument("--headless")
                
                driver = webdriver.Chrome(options=options)
                driver.maximize_window()
                logger.info("Chrome driver creado exitosamente")
                return driver
            else:
                raise ValueError(f"Navegador '{browser}' no soportado")
        except WebDriverException as e:
            logger.error(f"Error al crear el driver: {e}")
            raise

    @staticmethod
    def quit_driver(driver):
        """Cierra la instancia del driver"""
        try:
            if driver:
                driver.quit()
                logger.info("Driver cerrado exitosamente")
        except Exception as e:
            logger.error(f"Error al cerrar el driver: {e}")
