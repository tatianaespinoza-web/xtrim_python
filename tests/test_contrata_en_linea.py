import re
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.checkout_page import CheckoutPage
from utils.config import Config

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

    checkout.completar_datos_cliente(
        cedula=Config.TEST_CEDULA,
        telefono=Config.TEST_TELEFONO,
    )

    expect(checkout.input_cedula).to_be_visible(timeout=Config.NAVIGATION_TIMEOUT)
    expect(checkout.titulo_formulario).to_be_visible(timeout=Config.NAVIGATION_TIMEOUT)

