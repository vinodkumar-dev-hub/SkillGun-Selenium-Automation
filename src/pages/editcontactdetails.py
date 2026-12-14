
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ECD


class EditContactDetails(PageFactory):

    def __init__(self, driver):
        self.driver = driver

    locators = {
        'ECD': (By.XPATH, "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[1]/div[7]/div[2]/div/a"),

        'yes': (By.ID, 'ContentPlaceHolder1_RadioButtonList1_0'),

        'save': (By.ID, 'ContentPlaceHolder1_btnSubmit'),

        'success': (By.ID, 'ContentPlaceHolder1_pmsg')
    }

    def click_ECD(self):
        self.ECD.click()

    def click_yes(self):
        self.yes.click()

    def scroll_down(self):
        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight)"
        )

    def scroll_up(self):
        self.driver.execute_script(
            "window.scrollTo(0, 0)"
        )

    def click_save(self):
        WebDriverWait(self.driver, 15).until(
            ECD.element_to_be_clickable(self.save)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            self.save
        )

        self.save.click()

    def verify_success(self):
        return WebDriverWait(self.driver, 15).until(
            ECD.visibility_of(self.success)
        ).text

    def click_go_to_home(self):
        home = self.driver.find_element(
            By.XPATH,
            "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div/div/div[2]/div[3]/div[5]/div[2]/a"
        )

        home.click()
