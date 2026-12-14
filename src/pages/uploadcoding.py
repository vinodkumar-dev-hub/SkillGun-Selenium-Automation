
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UploadCodingTestAnswerPapers(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    locators = {
        'upload_coding_test_link': (
            By.XPATH,
            "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[6]/div[3]/a"
        )
    }

    def click_UCT(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.locators['upload_coding_test_link']
            )
        ).click()
