
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InterviewSchedule(PageFactory):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    locators = {
        'interview_schedule_link': (
            By.XPATH,
            "/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[3]/div[3]/a"
        )
    }

    def click_is(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.locators['interview_schedule_link']
            )
        ).click()








# from selenium.webdriver.common.by import By
# from seleniumpagefactory.Pagefactory import PageFactory
#
# class InterviewSchedule(PageFactory):
#     def __init__(self, driver):
#         self.driver = driver
#     locators= {
#         'Is':(By.XPATH,"/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[3]/div[3]/a")
#     }
#
#     def click_is(self):
#         self.Is.click()
