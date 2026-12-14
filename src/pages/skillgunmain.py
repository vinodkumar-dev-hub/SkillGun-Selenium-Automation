
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from src.utils.wait_utils import WaitUtils


class SkillGunMainPage(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    locators = {
        'mobile': (By.ID, 'ContentPlaceHolder1_tbPhoneNumber'),
        'email': (By.ID, 'ContentPlaceHolder1_tbEmail'),
        'pas': (By.ID, 'ContentPlaceHolder1_tbPassword'),
        'cb': (By.ID, 'lblPolicyAgreement'),
        'lg': (By.ID, 'ContentPlaceHolder1_btnLogin')
    }

    def enter_mobile(self, mobile):
        element = self.wait.wait_for_visible(self.locators['mobile'])
        element.clear()
        element.send_keys(mobile)

    def enter_email(self, email):
        element = self.wait.wait_for_visible(self.locators['email'])
        element.clear()
        element.send_keys(email)

    def enter_pas(self, pas):
        element = self.wait.wait_for_visible(self.locators['pas'])
        element.clear()
        element.send_keys(pas)

    def click_cb(self):
        element = self.wait.wait_for_clickable(self.locators['cb'])
        element.click()

    def click_lg(self):
        element = self.wait.wait_for_clickable(self.locators['lg'])
        element.click()
