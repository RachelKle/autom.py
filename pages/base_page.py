"""
Base Page - Clase base para todas las páginas (Page Object Model)
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

logger = logging.getLogger(__name__)


class BasePage:
    """Clase base que contiene métodos reutilizables para todas las páginas"""
    
    def __init__(self, driver, wait_time=10):
        """
        Inicializa la página base
        
        Args:
            driver: Instancia de WebDriver
            wait_time: Tiempo de espera predeterminado (segundos)
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_time)
        self.actions = ActionChains(driver)
        self.BASE_URL = "https://www.saucedemo.com"

    def navigate_to(self, url=""):
        """Navega a una URL"""
        full_url = self.BASE_URL + url if url else self.BASE_URL
        self.driver.get(full_url)
        logger.info(f"Navegando a: {full_url}")

    def wait_for_element(self, locator, timeout=10):
        """
        Espera a que un elemento sea visible
        
        Args:
            locator: Tupla (By, valor)
            timeout: Tiempo máximo de espera
            
        Returns:
            WebElement o None
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            logger.info(f"Elemento encontrado: {locator}")
            return element
        except TimeoutException:
            logger.warning(f"Timeout esperando elemento: {locator}")
            return None

    def wait_for_clickable(self, locator, timeout=10):
        """Espera a que un elemento sea clickeable"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            return element
        except TimeoutException:
            logger.warning(f"Timeout esperando elemento clickeable: {locator}")
            return None

    def click(self, locator):
        """Click seguro en un elemento"""
        try:
            element = self.wait_for_clickable(locator)
            if element:
                element.click()
                logger.info(f"Click realizado en: {locator}")
            else:
                logger.error(f"No se pudo clickear: {locator}")
        except Exception as e:
            logger.error(f"Error al clickear: {e}")

    def send_keys(self, locator, text):
        """Envía texto a un campo de entrada"""
        try:
            element = self.wait_for_element(locator)
            if element:
                element.clear()
                element.send_keys(text)
                logger.info(f"Texto '{text}' enviado a: {locator}")
            else:
                logger.error(f"No se pudo escribir en: {locator}")
        except Exception as e:
            logger.error(f"Error al escribir: {e}")

    def get_text(self, locator):
        """Obtiene el texto de un elemento"""
        try:
            element = self.wait_for_element(locator)
            if element:
                text = element.text
                logger.info(f"Texto obtenido: {text}")
                return text
            return ""
        except Exception as e:
            logger.error(f"Error al obtener texto: {e}")
            return ""

    def is_element_displayed(self, locator, timeout=5):
        """Verifica si un elemento está visible"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return element.is_displayed()
        except TimeoutException:
            return False

    def get_current_url(self):
        """Obtiene la URL actual"""
        return self.driver.current_url

    def take_screenshot(self, filename):
        """Toma una captura de pantalla"""
        try:
            self.driver.save_screenshot(filename)
            logger.info(f"Screenshot guardado: {filename}")
        except Exception as e:
            logger.error(f"Error al tomar screenshot: {e}")
