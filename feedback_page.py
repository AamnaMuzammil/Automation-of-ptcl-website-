from selenium.webdriver.common.by import By

class FeedbackPage:

    NAME=(By.ID,"txtName")
    MOBILE=(By.ID,"txtMobile")
    SUBJECT=(By.ID,"txtSubject")
    COMMENTS=(By.ID,"txtComments")
    SUBMIT=(By.ID,"btnSubmit")

    def __init__(self,driver):
        self.driver=driver

    def enter_name(self,name):
        self.driver.find_element(*self.NAME).send_keys(name)

    def enter_mobile(self,mobile):
        self.driver.find_element(*self.MOBILE).send_keys(mobile)

    def enter_subject(self,subject):
        self.driver.find_element(*self.SUBJECT).send_keys(subject)

    def enter_comments(self,comments):
        self.driver.find_element(*self.COMMENTS).send_keys(comments)

    def click_submit(self):
        self.driver.find_element(*self.SUBMIT).click()