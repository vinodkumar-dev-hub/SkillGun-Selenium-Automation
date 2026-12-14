
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SoftwareInstallation(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    locators = {
        'software_installation_link': (
            By.XPATH,
            "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[5]/div[2]/a/span[1]"
        )
    }

    def click_SI(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.locators['software_installation_link']
            )
        ).click()
