from playwright.sync_api import Page, Locator
from utils.config import Config


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str = Config.BASE_URL) -> None:
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: Locator, timeout: int = Config.DEFAULT_TIMEOUT) -> None:
        locator.wait_for(state="visible", timeout=timeout)
        locator.scroll_into_view_if_needed()
        locator.click(timeout=timeout)

    def fill(self, locator: Locator, value: str, timeout: int = Config.DEFAULT_TIMEOUT) -> None:
        locator.wait_for(state="visible", timeout=timeout)
        locator.fill(value)

    def is_visible(self, locator: Locator, timeout: int = 3000) -> bool:
        try:
            locator.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def cerrar_popup_si_existe(self, timeout_ms: int = 3000) -> None:
        popup_close = self.page.get_by_text("×", exact=True).or_(
            self.page.locator("button:has-text('×'), .modal-close, [aria-label='Close'], .close")
        ).first
        if self.is_visible(popup_close, timeout=timeout_ms):
            try:
                popup_close.click(force=True)
                self.page.wait_for_timeout(400)
            except Exception:
                pass
