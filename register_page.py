from selenium.webdriver.common.by import By

class SignUpPage:

    NAME=(By.ID,"txtName")
    EMAIL=(By.ID,"txtEmail")
    PASSWORD=(By.ID,"txtPassword")
    CONFIRM=(By.ID,"txtConfirmPassword")
    REGISTER=(By.ID,"btnRegister")

    def __init__(self,driver):
        self.driver=driver

    def enter_name(self,name):
        self.driver.find_element(*self.NAME).send_keys(name)

    def enter_email(self,email):
        self.driver.find_element(*self.EMAIL).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def confirm_password(self,password):
        self.driver.find_element(*self.CONFIRM).send_keys(password)

    def click_register(self):
        self.driver.find_element(*self.REGISTER).click()