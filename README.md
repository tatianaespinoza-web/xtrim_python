# Xtrim - Pruebas Automatizadas con Playwright (Python)

Suite de pruebas end-to-end para el sitio público de [Xtrim Ecuador](https://www.xtrim.com.ec), construida con **Playwright** y **Pytest**, siguiendo el patrón **Page Object Model (POM)**.

El flujo cubierto es la navegación desde la Home hasta el **paso 3 del formulario de "Contrata en línea"** (`/checkout`):

1. **Paso 1 - Validar cobertura**: cierre del banner promocional, clic en el campo "Ciudad *", búsqueda de la ciudad en el combobox ("Buscar..."), selección de la opción, ingreso de dirección y clic en "Validar cobertura".
2. **Paso 2 - Selección de plan**: clic en el botón de selección del primer plan disponible (Seleccionar / Contratar / Continuar / Lo quiero).
3. **Paso 3 - Datos del cliente**: llenado de cédula y teléfono, validación de que aparezca el formulario "Completa tus datos".

## Estructura del proyecto

```
xtrim-playwright-python/
├── conftest.py                  # Fixtures globales (lanzamiento del navegador, captura en fallo)
├── pytest.ini                   # Configuración de Pytest
├── requirements.txt             # Dependencias del proyecto
├── .gitignore
├── pages/
│   ├── base_page.py             # Acciones comunes (click, fill, is_visible, cerrar popup)
│   └── checkout_page.py         # Flujo de "Contrata en línea" (pasos 1 y 2, inicio del 3)
├── tests/
│   └── test_contrata_en_linea.py
├── utils/
│   └── config.py                # URLs, timeouts y datos de prueba configurables
└── screenshots/                 # Capturas automáticas cuando un test falla
```

## Requisitos

- Python 3.10+
- pip

## Instalación

```bash
git clone <url-del-repositorio>
cd xtrim-playwright-python
pip install -r requirements.txt
playwright install chromium
```

### Dependencias (`requirements.txt`)

```
playwright==1.49.1
pytest==8.3.4
pytest-playwright==0.5.2
```

## Configuración de Pytest (`pytest.ini`)

```ini
[pytest]
testpaths = tests
addopts = -ra --browser chromium
```

## `conftest.py` — fixtures globales

- **`browser_type_launch_args`**: lanza Chromium con `--start-maximized`.
- **`browser_context_args`**: configura `no_viewport=True`, `locale="es-EC"` y `timezone_id="America/Guayaquil"`.
- **`capturar_pantalla_en_fallo`**: fixture `autouse` que, si el test falla, guarda un screenshot de página completa en `screenshots/` con el nombre `{nombre_test}_{timestamp}.png`.

## `pages/base_page.py` — acciones comunes

| Método | Qué hace |
|---|---|
| `navigate(url)` | Navega a una URL, espera `domcontentloaded` |
| `click(locator, timeout)` | Espera visibilidad, hace scroll al elemento y clic |
| `fill(locator, value, timeout)` | Espera visibilidad y llena el campo |
| `is_visible(locator, timeout)` | Devuelve `True`/`False` sin lanzar excepción |
| `cerrar_popup_si_existe(timeout_ms)` | Cierra modales genéricos (`×`, `.modal-close`, `[aria-label='Close']`, `.close`) si aparecen |

## `pages/checkout_page.py` — Page Object del checkout

**Locators principales:**
- `titulo_paso1`, `btn_cerrar_promo` (`#promoClose`)
- `select_ciudad` (textbox "Ciudad"), `input_buscar_ciudad` (textbox "Buscar...")
- `input_direccion`, `btn_validar_cobertura`
- `cards_planes`, `btn_seleccionar_plan` (botón/link con texto Seleccionar/Contratar/Continuar/Lo quiero, case-insensitive)
- `titulo_formulario` ("Completa tus datos"), `input_cedula`, `input_telefono`
- `checkbox_autorizacion`, `btn_enviar_solicitud`

**Métodos:**
- `cerrar_promo_si_existe()` — cierra el banner `#promoClose` si está visible
- `validar_cobertura(ciudad, direccion)` — clic en Ciudad, clic en Buscar..., escribe la ciudad, selecciona la opción exacta, llena dirección, acepta sugerencia si aparece, clic en Validar cobertura
- `seleccionar_primer_plan()`
- `completar_datos_cliente(cedula, telefono)`
- `aceptar_autorizacion()`
- `click_enviar_solicitud()`

## `utils/config.py` — configuración centralizada

```python
BASE_URL = os.getenv("BASE_URL", "https://www.xtrim.com.ec")

DEFAULT_TIMEOUT = 4000
NAVIGATION_TIMEOUT = 30000

INTERNET_PATH = f"{BASE_URL}/internet"
TV_PATH = f"{BASE_URL}/television"
COMBOS_PATH = f"{BASE_URL}/combos"
CHECKOUT_PATH = f"{BASE_URL}/checkout"

TEST_CIUDAD = os.getenv("TEST_CIUDAD", "Guayaquil")
TEST_DIRECCION = os.getenv("TEST_DIRECCION", "Av. Francisco de Orellana")
TEST_CEDULA = os.getenv("TEST_CEDULA", "0102030405")
TEST_TELEFONO = os.getenv("TEST_TELEFONO", "0991234567")
```

Todos los valores pueden sobrescribirse con variables de entorno, por ejemplo:

```bash
TEST_CIUDAD="Quito" TEST_DIRECCION="Av. Amazonas y Naciones Unidas" pytest tests/test_contrata_en_linea.py
```

## `tests/test_contrata_en_linea.py`

```python
def test_flujo_contrata_en_linea_hasta_paso_3(page: Page):
    home = HomePage(page)
    checkout = CheckoutPage(page)

    home.cargar_home()
    checkout.cerrar_promo_si_existe()
    home.ir_a_contrata_en_linea()
    page.wait_for_load_state("networkidle")
    expect(page).to_have_url(re.compile(r".*checkout.*", re.IGNORECASE))

    expect(checkout.titulo_paso1).to_be_visible(timeout=Config.NAVIGATION_TIMEOUT)
    expect(checkout.select_ciudad).to_be_visible(timeout=Config.NAVIGATION_TIMEOUT)
    expect(checkout.select_ciudad).to_be_enabled(timeout=Config.NAVIGATION_TIMEOUT)

    checkout.validar_cobertura(Config.TEST_CIUDAD, Config.TEST_DIRECCION)

    expect(checkout.btn_seleccionar_plan).to_be_visible(timeout=Config.NAVIGATION_TIMEOUT)
    checkout.seleccionar_primer_plan()

    checkout.completar_datos_cliente(cedula=Config.TEST_CEDULA, telefono=Config.TEST_TELEFONO)

    expect(checkout.input_cedula).to_be_visible(timeout=Config.NAVIGATION_TIMEOUT)
    expect(checkout.titulo_formulario).to_be_visible(timeout=Config.NAVIGATION_TIMEOUT)
```

## Ejecución de las pruebas

Ejecutar toda la suite:

```bash
pytest
```

Ejecutar solo el flujo de "Contrata en línea":

```bash
pytest tests/test_contrata_en_linea.py -v
```

Ejecutar en modo visible (headed), maximizado:

```bash
pytest --headed -s
```

Ejecutar despacio para seguir los pasos visualmente:

```bash
pytest --headed -s --slowmo 500
```

Modo debug paso a paso (Playwright Inspector):

```powershell
$env:PWDEBUG=1; pytest --headed -s tests/test_contrata_en_linea.py
```

## Capturas de pantalla en fallos

`conftest.py` incluye la fixture automática `capturar_pantalla_en_fallo`, que toma una captura de pantalla completa cada vez que un test falla y la guarda en `screenshots/` con el nombre del test y la marca de tiempo. `.gitignore` excluye los `.png` generados del control de versiones.

## Tecnologías utilizadas

- [Playwright](https://playwright.dev/python/) — automatización de navegador
- [Pytest](https://docs.pytest.org/) — framework de pruebas
- [pytest-playwright](https://github.com/microsoft/playwright-pytest) — integración de Playwright con Pytest