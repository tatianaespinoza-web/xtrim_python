import re
from playwright.sync_api import Page
from pages.base_page import BasePage
from utils.config import Config


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.titulo_paso1 = page.get_by_text("Valida la cobertura en tu zona", exact=False).first

        self.btn_cerrar_promo = page.locator("#promoClose")

        self.select_ciudad = page.get_by_role("textbox", name="Ciudad", exact=False).first
        self.input_buscar_ciudad = page.get_by_role("textbox", name="Buscar...", exact=False).first

        self.input_direccion = page.get_by_label("Dirección", exact=False).or_(
            page.get_by_placeholder("Dirección", exact=False)
        ).or_(
            page.locator("input[name='direccion'], input[placeholder*='irecci']")
        ).first

        self.btn_validar_cobertura = page.get_by_role("button", name="Validar cobertura", exact=False).first

        self.cards_planes = page.locator(".plan-card, .card, article").first

        self.btn_seleccionar_plan = page.get_by_role(
            "button", name=re.compile("Seleccionar|Contratar|Continuar|Lo quiero", re.IGNORECASE)
        ).or_(
            page.get_by_role("link", name=re.compile("Seleccionar|Contratar|Continuar|Lo quiero", re.IGNORECASE))
        ).first

        self.titulo_formulario = page.get_by_role(
            "heading", name="Completa tus datos", exact=False
        ).first

        self.input_cedula = page.get_by_role("textbox", name="Cédula", exact=False).first
        self.input_telefono = page.get_by_role("textbox", name="Número de celular", exact=False).or_(
            page.get_by_role("textbox", name="Celular", exact=False)
        ).first

        self.checkbox_autorizacion = page.get_by_role("checkbox").first
        self.btn_enviar_solicitud = page.get_by_role("button", name="Enviar solicitud", exact=False).first

    def cerrar_promo_si_existe(self) -> None:
        if self.is_visible(self.btn_cerrar_promo, timeout=3000):
            self.click(self.btn_cerrar_promo)

    def validar_cobertura(self, ciudad: str, direccion: str) -> None:

        self.select_ciudad.wait_for(state="visible", timeout=Config.NAVIGATION_TIMEOUT)
        self.click(self.select_ciudad)

        self.input_buscar_ciudad.wait_for(state="visible", timeout=Config.NAVIGATION_TIMEOUT)
        self.click(self.input_buscar_ciudad)
        self.input_buscar_ciudad.fill(ciudad)

        opcion_ciudad = self.page.get_by_role("option", name=ciudad, exact=True).first
        opcion_ciudad.wait_for(state="visible", timeout=Config.NAVIGATION_TIMEOUT)
        self.click(opcion_ciudad)

        self.fill(self.input_direccion, direccion)

        sugerencia_direccion = self.page.get_by_role("option").first
        if self.is_visible(sugerencia_direccion, timeout=4000):
            self.click(sugerencia_direccion)

        self.click(self.btn_validar_cobertura)

    def seleccionar_primer_plan(self) -> None:
        self.click(self.btn_seleccionar_plan)

    def completar_datos_cliente(self, cedula: str, telefono: str) -> None:
        if self.is_visible(self.input_cedula):
            self.fill(self.input_cedula, cedula)
        if self.is_visible(self.input_telefono):
            self.fill(self.input_telefono, telefono)

    def aceptar_autorizacion(self) -> None:
        if self.is_visible(self.checkbox_autorizacion):
            self.checkbox_autorizacion.check(force=True)

    def click_enviar_solicitud(self) -> None:
        self.click(self.btn_enviar_solicitud)
