
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from src.utils.wait_utils import WaitUtils


class NewPlacementdriveApply(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    locators = {
        'placement': (By.ID, "ContentPlaceHolder1_ahrefnewdrive")
    }

    def click_placement(self):
        element = self.wait.wait_for_clickable(
            self.locators['placement']
        )
        element.click()
