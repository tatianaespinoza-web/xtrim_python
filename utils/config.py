import os


class Config:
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
