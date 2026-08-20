import os
import pytest
from datetime import datetime
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "args": ["--start-maximized"],
    }

def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "no_viewport": True,
        "locale": "es-EC",
        "timezone_id": "America/Guayaquil",
    }


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def capturar_pantalla_en_fallo(request, page: Page):
    yield

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        screenshots_dir = "screenshots"
        os.makedirs(screenshots_dir, exist_ok=True)

        test_name = request.node.name
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{test_name}_{timestamp}.png"
        filepath = os.path.join(screenshots_dir, filename)

        try:
            page.screenshot(path=filepath, full_page=True)
            print(f"\n📸 Captura de pantalla guardada en: {filepath}")
        except Exception as e:
            print(f"\n⚠️ No se pudo tomar la captura de pantalla: {e}")
