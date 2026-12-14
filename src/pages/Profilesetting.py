
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from src.utils.wait_utils import WaitUtils


class Profilesettings(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    locators = {
        'ps': (By.XPATH, "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[4]/div[3]/a")
    }

    def click_ps(self):
        element = self.wait.wait_for_clickable(
            self.locators['ps']
        )
        element.click()

    def scroll_down(self):
        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight)"
        )
