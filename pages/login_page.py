"""
Login Page - Página de autenticación
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    """Página de Login del sitio Sauce Demo"""
    
    # Locadores
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")
    
    def __init__(self, driver):
        """Inicializa la página de login"""
        super().__init__(driver)
        self.navigate_to()
    
    def login(self, username, password):
        """
        Realiza el login
        
        Args:
            username (str): Nombre de usuario
            password (str): Contraseña
        """
        logger.info(f"Intentando login con usuario: {username}")
        self.send_keys(self.USERNAME_INPUT, username)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
    
    def login_valid_user(self):
        """Login con credenciales válidas"""
        self.login("standard_user", "secret_sauce")
    
    def login_locked_user(self):
        """Login con usuario bloqueado"""
        self.login("locked_out_user", "secret_sauce")
    
    def login_problem_user(self):
        """Login con usuario problemático"""
        self.login("problem_user", "secret_sauce")
    
    def get_error_message(self):
        """Obtiene el mensaje de error"""
        return self.get_text(self.ERROR_MESSAGE)
    
    def is_error_displayed(self):
        """Verifica si hay un mensaje de error"""
        return self.is_element_displayed(self.ERROR_MESSAGE, timeout=5)
    
    def is_login_button_visible(self):
        """Verifica si el botón de login es visible"""
        return self.is_element_displayed(self.LOGIN_BUTTON, timeout=5)
