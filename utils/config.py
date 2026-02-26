"""
Configuración de constantes y variables de entorno
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# URLs
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")

# Credenciales de prueba
VALID_USERNAME = os.getenv("VALID_USERNAME", "standard_user")
VALID_PASSWORD = os.getenv("VALID_PASSWORD", "secret_sauce")
LOCKED_USERNAME = os.getenv("LOCKED_USERNAME", "locked_out_user")
INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "wrong_password"

# Configuración del navegador
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "15"))

# Configuración de logs
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_DIR = os.getenv("LOG_DIR", "logs")

# Configuración de reportes
SCREENSHOT_ON_FAILURE = os.getenv("SCREENSHOT_ON_FAILURE", "true").lower() == "true"
SCREENSHOT_DIR = os.getenv("SCREENSHOT_DIR", "screenshots")

# Crear directorios si no existen
for directory in [LOG_DIR, SCREENSHOT_DIR]:
    os.makedirs(directory, exist_ok=True)
