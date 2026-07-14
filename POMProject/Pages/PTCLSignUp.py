from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class SignUpPage:
    def __init__(self, driver):
        self.driver = driver

    def _find_element(self, *candidates):
        for by, value in candidates:
            try:
                return self.driver.find_element(by, value)
            except Exception:
                continue
        raise LookupError("Unable to locate the requested sign-up field")

    def enter_username(self, name):
        self._find_element((By.NAME, "FullName"), (By.CSS_SELECTOR, "input[placeholder='* Enter Name']")).send_keys(name)

    def select_Connection(self, value):
        if not value:
            return

        mapping = {
            "ptcl connection": "PTCL Telephone",
            "evo 2023": "EVO/Charji",
            "evo/charji": "EVO/Charji",
            "ptcl telephone": "PTCL Telephone",
        }

        display_value = mapping.get(value.strip().lower(), value)
        Select(self._find_element((By.ID, "ProductId"), (By.NAME, "ProductId"))).select_by_visible_text(display_value)

    def enter_ConnectionNum(self, value):
        self._find_element((By.ID, "SERVICE_ID"), (By.NAME, "SERVICE_ID")).send_keys(value)

    def enter_Email(self, value):
        self._find_element((By.NAME, "EmailAddress"), (By.CSS_SELECTOR, "input[placeholder='* Enter Email Address']")).send_keys(value)

    def enter_Password(self, value):
        self._find_element((By.ID, "Password"), (By.NAME, "Password")).send_keys(value)

    def enter_ConfirmPassword(self, value):
        self._find_element((By.ID, "ConfirmPassword"), (By.NAME, "ConfirmPassword")).send_keys(value)

    def enter_Register_Button(self):
        self._find_element((By.NAME, "registeruser"), (By.CSS_SELECTOR, "input[value='Register']")).click()
