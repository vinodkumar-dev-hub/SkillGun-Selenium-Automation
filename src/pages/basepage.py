
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    # Scroll to bottom
    def scroll_down(self):
        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight)"
        )

    # Scroll to top
    def scroll_up(self):
        self.driver.execute_script(
            "window.scrollTo(0, 0)"
        )

    # Scroll to particular element
    def scroll_to_element(self, locator):

        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

        return element

    # Click particular element
    def click_element(self, locator):

        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )

        element.click()
