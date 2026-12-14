
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from src.utils.wait_utils import WaitUtils


class EditEducationalDetails(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    locators = {
        'EED': (By.XPATH, "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[1]/div[7]/div[3]/div/a")
    }

    def click_EED(self):
        element = self.wait.wait_for_clickable(
            self.locators['EED']
        )
        element.click()
