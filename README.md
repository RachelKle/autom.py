# Saucedemo Python Automation Framework

Framework de automatización profesional basado en **Patrón Page Object Model** para testing de aplicaciones web usando Selenium y Pytest.

## 🎯 Características

- ✅ **Page Object Model (POM)** - Estructura mantenible y escalable
- ✅ **Selenium WebDriver** - Automatización web robusta
- ✅ **Pytest** - Framework de testing potente
- ✅ **Logging completo** - Trazabilidad de ejecuciones
- ✅ **Factory Pattern** - Gestión centralizada de drivers
- ✅ **Manejo de esperas** - Wait explícitas y robustas
- ✅ **Casos de prueba profesionales** - Login y compra
- ✅ **Documentación completa** - Docstrings en todo el código

## 📁 Estructura del Proyecto

```
saucedemo-python-framework/
│
├── pages/                      # Page Objects (POM)
│   ├── __init__.py
│   ├── base_page.py           # Clase base con métodos comunes
│   ├── login_page.py          # Página de login
│   └── inventory_page.py      # Página de productos
│
├── tests/                      # Suite de tests
│   ├── __init__.py
│   ├── test_login.py          # Tests de autenticación
│   └── test_purchase.py       # Tests de compra
│
├── utils/                      # Utilidades
│   ├── __init__.py
│   └── driver_factory.py      # Factory para crear drivers
│
├── pytest.ini                 # Configuración de pytest
├── requirements.txt           # Dependencias del proyecto
└── README.md                  # Este archivo
```

## 🚀 Configuración e Instalación

### Requisitos previos
- Python 3.8+
- Chrome navegador
- ChromeDriver (compatible con tu versión de Chrome)

### Instalación

1. **Clonar o descargar el proyecto**
```bash
git clone <repository-url>
cd saucedemo-python-framework
```

2. **Crear entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

## 🧪 Ejecución de Pruebas

### Ejecutar todas las pruebas
```bash
pytest
```

### Ejecutar pruebas específicas
```bash
# Solo tests de login
pytest tests/test_login.py

# Solo tests de compra
pytest tests/test_purchase.py

# Test específico
pytest tests/test_login.py::TestLogin::test_login_with_valid_credentials
```

### Opciones útiles de pytest
```bash
# Modo verbose
pytest -v

# Mostrar salida en consola
pytest -s

# Ejecutar en paralelo (requiere pytest-xdist)
pytest -n auto

# Detener en primer fallo
pytest -x

# Generar reporte HTML
pytest --html=report.html
```

## 📝 Casos de Prueba Implementados

### Test Login
- ✅ Login exitoso con credenciales válidas
- ✅ Login fallido con usuario inválido
- ✅ Login fallido con contraseña inválida
- ✅ Login con usuario bloqueado
- ✅ Login con credenciales vacías

### Test Purchase
- ✅ Añadir un único producto al carrito
- ✅ Añadir múltiples productos al carrito
- ✅ Verificar disponibilidad de productos
- ✅ Logout después de shopping

## 🏗️ Patrón Page Object Model

El framework utiliza POM para separar la lógica de tests de los selectores:

```python
# pages/base_page.py
class BasePage:
    """Clase base con métodos reutilizables"""
    - wait_for_element()
    - click()
    - send_keys()
    - get_text()
    - is_element_displayed()

# pages/login_page.py
class LoginPage(BasePage):
    """Página específica heredando de BasePage"""
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    
    def login(self, username, password):
        """Método de alto nivel para login"""
```

## 🔍 Características principales del código

### 1. Driver Factory (`utils/driver_factory.py`)
- Crea instancias de WebDriver
- Configura opciones de Chrome
- Manejo de excepciones robusto

```python
driver = DriverFactory.create_driver()
# ... tests
DriverFactory.quit_driver(driver)
```

### 2. Base Page (`pages/base_page.py`)
- Métodos reutilizables para todas las páginas
- Esperas explícitas con WebDriverWait
- Logging integrado
- Manejo de acciones comunes

### 3. Page Objects Específicas
- Encapsulan la lógica de interacción con la página
- Exponen métodos de alto nivel
- Mantienen los selectores centralizados

### 4. Tests (`tests/test_*.py`)
- Utilizan fixtures de pytest
- Logging detallado
- Setup/Teardown automático
- Assertions descriptivas

## 💡 Mejores Prácticas Implementadas

✅ **Patrón POM** - Separación de concerns
✅ **Logging** - Trazabilidad completa
✅ **Esperas explícitas** - Evita esperas hardcodeadas
✅ **Fixtures** - Setup/teardown automatizado
✅ **Docstrings** - Documentación en el código
✅ **Manejo de errores** - Try/catch y logging
✅ **Naming conventions** - Nombres claros y descriptivos

## 🔧 Personalización

### Cambiar URL base
En [base_page.py](pages/base_page.py#L16):
```python
self.BASE_URL = "https://tu-url.com"
```

### Añadir nuevas páginas
1. Crear `pages/nueva_page.py` heredando de `BasePage`
2. Definir locadores como atributos de clase
3. Implementar métodos de interacción
4. Crear tests correspondientes en `tests/test_nuevas.py`

### Configurar Pytest
Editar [pytest.ini](pytest.ini) para ajustar:
- Logging
- Markers personalizados
- Plugins adicionales

## 📊 Extensiones Sugeridas

Para elevar aún más la calidad del portfolio:

```bash
# Reportes HTML mejorados
pytest-html-better

# Captura de pantallas en fallos
pytest-screenshot

# Integración con CI/CD
pytest-ci

# Data-driven tests
pytest-parametrize

# Manejo de configuración
python-decouple
```

## 🐛 Debugging

### Ver logs en detalle
```bash
pytest -v -s --log-cli-level=DEBUG
```

### Pausar en fallos
```python
# En el test
import pdb; pdb.set_trace()
```

### Captura de pantalla en fallo
```python
def test_ejemplo(self):
    try:
        # Test
    except Exception:
        self.inventory.take_screenshot("error_screenshot.png")
```

## 📚 Recursos Útiles

- [Selenium Documentation](https://selenium.dev/documentation/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Page Object Model](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [Sauce Labs Demo Site](https://www.saucedemo.com/)

## 👤 Autor

Framework creado para portfolio profesional de QA Automation Raquel Klepache

## 📄 Licencia

MIT License

---

**Nota:** Este framework está optimizado para la página de prueba [Sauce Labs Demo](https://www.saucedemo.com/). Adaptable a otros sitios web modificando los locadores y las páginas.
