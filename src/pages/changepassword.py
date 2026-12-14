
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ChangePassword(PageFactory):

    def __init__(self, driver):
        self.driver = driver

    locators = {
        'CP': (
            By.XPATH,
            "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[1]/div[7]/div[1]/div/input"
        ),

        'current_password': (
            By.ID,
            'ContentPlaceHolder1_tbOldpassword'
        ),

        'new_password': (
            By.ID,
            'ContentPlaceHolder1_tbNewPassword'
        ),

        'save': (
            By.ID,
            'ContentPlaceHolder1_btnsave'
        ),

        'cancel': (
            By.ID,
            'ContentPlaceHolder1_btnCancel'
        )
    }

    def click_CP(self):
        self.CP.click()

    def enter_current_password(self, password):
        self.current_password.send_keys(password)

    def enter_new_password(self, password):
        self.new_password.send_keys(password)

    def click_save(self):
        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.save)
        )
        self.save.click()

    def click_cancel(self):
        self.cancel.click()
