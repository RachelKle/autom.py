# Framework de Automatización - Guía de Inicio Rápido

## ⚡ Instalación rápida (5 minutos)

### Windows
```bash
# 1. Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar tests
run_tests.bat all
```

### macOS/Linux
```bash
# 1. Crear entorno virtual
python -m venv venv
source venv/bin/activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar tests
chmod +x run_tests.sh
./run_tests.sh all
```

## 📁 Descripción de archivos

| Archivo | Descripción |
|---------|-------------|
| `pages/base_page.py` | Clase base con métodos comunes para todas las páginas |
| `pages/login_page.py` | Page Object para página de login |
| `pages/inventory_page.py` | Page Object para página de inventario |
| `tests/test_login.py` | Suite de tests de autenticación |
| `tests/test_purchase.py` | Suite de tests de compra |
| `utils/driver_factory.py` | Factory para crear instancias de WebDriver |
| `utils/config.py` | Configuración centralizada |
| `pytest.ini` | Configuración de pytest |
| `requirements.txt` | Dependencias del proyecto |

## 🔍 Estructura de tests

### Test de Login
```python
def test_login_with_valid_credentials(self):
    """Test login exitoso"""
    login_page = LoginPage(self.driver)
    login_page.login_valid_user()
    inventory = InventoryPage(self.driver)
    assert inventory.get_product_count() > 0
```

### Test de Compra
```python
def test_add_multiple_products_to_cart(self):
    """Test añadir múltiples productos"""
    inventory = self.login_standard_user()
    inventory.add_product_to_cart("Sauce Labs Backpack")
    assert inventory.get_cart_count() == 1
```

## 🎯 Próximos pasos

1. **Añadir más página objects**
   - Crear `pages/cart_page.py` para página del carrito
   - Crear `pages/checkout_page.py` para checkout

2. **Expandir tests**
   - Agregar tests de checkout
   - Agregar tests de filtrado y sorting
   - Agregar tests de performance

3. **Integración continua**
   - Usar GitHub Actions (`.github/workflows/tests.yml`)
   - Integrar con Jenkins o GitLab CI

4. **Reporting**
   - Generar reportes HTML con `pytest-html`
   - Usar Allure para reportes avanzados

## ✅ Checklist antes de usar en portfolio

- [ ] Cambiar URLs de ejemplo a tu aplicación
- [ ] Agregar más tests según tu lógica de negocio
- [ ] Crear archivo `.env` basado en `.env.example`
- [ ] Subir a repositorio GitHub público
- [ ] Crear README detallado en GitHub
- [ ] Añadir badge de CI/CD
- [ ] Documentar cómo ejecutar tests

## 🤝 Contribuciones

Este es un framework base. Siéntete libre de:
- Agregar nuevas páginas
- Crear más tests
- Mejorar la documentación
- Refactorizar código

---

**Listo para portfolio profesional** ✨
