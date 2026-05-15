# Proyecto de Automatización con Selenium y Pytest

## 🎯 Propósito del proyecto
Este proyecto tiene como objetivo **automatizar pruebas funcionales** sobre la aplicación web [SauceDemo](https://www.saucedemo.com/).  
Se busca validar flujos críticos como:
- Inicio de sesión con credenciales válidas e inválidas.
- Navegación y selección de productos.
- Operaciones de carrito de compras.
- Cierre de sesión y redirección a la página de login.

El propósito principal es **aprender y aplicar buenas prácticas de QA Automation** utilizando Page Object Model (POM), pruebas parametrizadas y reportes claros.

---

## 🛠️ Tecnologías utilizadas
- **Python 3.10+** → Lenguaje principal de desarrollo.
- **Pytest** → Framework de testing, soporta parametrización y reportes.
- **Selenium WebDriver** → Automatización de interacción con el navegador.
- **ChromeDriver / EdgeDriver** → Drivers para ejecutar las pruebas en navegadores reales.
- **pytest-html** → Generación de reportes HTML de ejecución.


---## 📂 Estructura del proyecto
automatizacion/
│
├── pages/                     # Page Objects (modelo POM)
│   ├── base_page.py           # Clase base con métodos comunes (find, click, type, etc.)
│   ├── login_page.py          # Página de login
│   ├── products_page.py       # Página de productos
│   └── cart_page.py           # Página del carrito
│
├── tests/                     # Casos de prueba
│   ├── conftest.py            # Fixtures compartidos (ej. driver de Selenium)
│   ├── test_cart.py           # Pruebas de agregar productos al carrito
│   └── test_page.py           # Pruebas de logout y navegación
│
├── requirements.txt           # Dependencias del proyecto
└── README.md                  # Documentación del proyecto


## 🚀 Ejecución de pruebas

1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt


**Ejecutar todas las pruebas:
pytest -v

**Ejecutar un archivo específico:
pytest tests/test_cart.py
pytest tests/test_page.py

** Generar Reporte HTML:
pytest --html=report.html --self-contained-html