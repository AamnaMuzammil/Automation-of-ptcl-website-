from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class ContactUsPage:
    def __init__(self, driver):
        self.driver = driver

    def _find_element(self, *candidates):
        for by, value in candidates:
            try:
                return self.driver.find_element(by, value)
            except Exception:
                continue
        raise LookupError("Unable to locate the requested feedback field")

    def enter_askAbout(self, value):
        if not value:
            return
        Select(self._find_element((By.ID, "Cont_About"), (By.NAME, "Cont_About"))).select_by_visible_text(value)

    def enter_feedBackType(self, value):
        if not value:
            return
        Select(self._find_element((By.ID, "Cont_Feed_Type"), (By.NAME, "Cont_Feed_Type"))).select_by_visible_text(value)

    def enter_MDN(self, value):
        self._find_element((By.ID, "phone-num"), (By.NAME, "Cust_Phone")).send_keys(value)

    def enter_Subject(self, value):
        self._find_element((By.ID, "Cust_Subject"), (By.NAME, "Cust_Subject")).send_keys(value)

    def enter_AskTerrif(self, value):
        if not value:
            return
        Select(self._find_element((By.ID, "Cont_Ask_About"), (By.NAME, "Cont_Ask_About"))).select_by_visible_text(value)

    def enter_username(self, value):
        self._find_element((By.ID, "Cust_Name"), (By.NAME, "Cust_Name")).send_keys(value)

    def enter_MobileNum(self, value):
        self._find_element((By.ID, "mobile-num"), (By.NAME, "Cust_Mobile")).send_keys(value)

    def enter_Comment(self, value):
        self._find_element((By.ID, "Cust_Comments"), (By.NAME, "Cust_Comments")).send_keys(value)
