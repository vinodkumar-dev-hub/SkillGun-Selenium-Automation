
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AttendedDrives(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    locators = {
        'attended_drives_link': (
            By.ID,
            "ContentPlaceHolder1_ahrefattenddrive"
        )
    }

    def click_ATD(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.locators['attended_drives_link']
            )
        ).click()
