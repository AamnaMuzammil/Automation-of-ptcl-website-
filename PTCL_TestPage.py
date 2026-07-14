import time
import unittest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from POMProject.Pages.PTCLSignUp import SignUpPage
from POMProject.Pages.PTCL_FeedBack import ContactUsPage


class PtclTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install())
        )
        cls.driver.implicitly_wait(5)
        cls.driver.maximize_window()

    ####################################################
    # SIGN UP POSITIVE
    ####################################################

    def test_SignUp_Positive(self):

        driver = self.driver
        driver.get("https://ptcl.com.pk/Customer/Register")

        sign = SignUpPage(driver)

        sign.enter_username("Ali Raza")
        time.sleep(2)

        sign.select_Connection("PTCL Connection")
        time.sleep(2)

        sign.enter_ConnectionNum("A20192299")
        time.sleep(2)

        sign.enter_Email("ali@ssuet.edu.pk")
        time.sleep(2)

        sign.enter_Password("ali+raza2023")
        time.sleep(2)

        sign.enter_ConfirmPassword("ali+raza2023")
        time.sleep(2)

        sign.enter_Register_Button()
        time.sleep(2)

    ####################################################
    # SIGN UP NEGATIVE
    ####################################################

    def test_SignUp_Negative(self):

        driver = self.driver
        driver.get("https://ptcl.com.pk/Customer/Register")

        sign = SignUpPage(driver)

        sign.enter_username("Ali2023#")
        time.sleep(2)

        sign.select_Connection("EVO 2023")
        time.sleep(2)

        sign.enter_ConnectionNum("")
        time.sleep(2)

        sign.enter_Email("ali@")
        time.sleep(2)

        sign.enter_Password("ali")
        time.sleep(2)

        sign.enter_ConfirmPassword("ali")
        time.sleep(2)

        sign.enter_Register_Button()
        time.sleep(2)

    ####################################################
    # FEEDBACK POSITIVE
    ####################################################

    def test_FeedBack_Positive(self):

        driver = self.driver
        driver.get("https://ptcl.com.pk/ContactUs/Feedback")

        text = ContactUsPage(driver)

        text.enter_askAbout("Personal")
        time.sleep(2)

        text.enter_feedBackType("Complaint")
        time.sleep(2)

        text.enter_MDN("02134811899")
        time.sleep(2)

        text.enter_Subject("Hanging Issue in the Internet")
        time.sleep(2)

        text.enter_AskTerrif("Product")
        time.sleep(2)

        text.enter_username("Sabiha")
        time.sleep(2)

        text.enter_MobileNum("03337898980")
        time.sleep(2)

        text.enter_Comment(
            "Request for bug fixing (Internet issue) as soon as possible"
        )
        time.sleep(2)

    ####################################################
    # FEEDBACK NEGATIVE
    ####################################################

    def test_FeedBackBlank_Negative(self):

        driver = self.driver
        driver.get("https://ptcl.com.pk/ContactUs/Feedback")

        text = ContactUsPage(driver)

        text.enter_askAbout("")
        time.sleep(2)

        text.enter_feedBackType("")
        time.sleep(2)

        text.enter_MDN("")
        time.sleep(2)

        text.enter_Subject("")
        time.sleep(2)

        text.enter_AskTerrif("")
        time.sleep(2)

        text.enter_username("")
        time.sleep(2)

        text.enter_MobileNum("")
        time.sleep(2)

        text.enter_Comment("")
        time.sleep(2)

    ####################################################

    @classmethod
    def tearDownClass(cls):
        cls.driver.close()
        cls.driver.quit()


if __name__ == "__main__":
    unittest.main()