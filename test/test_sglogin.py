from  selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from src.pages.modelresume import ModelResume
from src.pages.skillgunmain import SkillGunMainPage
from src.pages.newplacementdriveapply import NewPlacementdriveApply
from src.pages.Profilesetting import Profilesettings
from src.pages.interviewschedule import InterviewSchedule
from src.pages.applieddrives import AppliedDrives
from src.pages.editeducation import EditEducationalDetails
from src.pages.editcontactdetails import EditContactDetails
from src.pages.changepassword import ChangePassword
from src.pages.attendeddrives import AttendedDrives
from src.pages.coursematerial import CourseMaterials
from src.pages.softwareinstalation import SoftwareInstallation
from src.pages.codingtestresults import CodingTestResults
from src.pages.selfintro import SelfIntroduction
from src.pages.uploadcoding import UploadCodingTestAnswerPapers
from src.pages.yourqr import YourQRCode
from src.pages.displayattendence import DisplayMyAttendance
from src.pages.scheduledtest import ScheduledDriveTests
import time




driver = webdriver.Chrome()

def test_login():
    driver.get("https://skillgun.com")

    s = SkillGunMainPage(driver)

    s.enter_mobile('7674037524')
    s.enter_email('vinnukumarc.dev@gmail.com')
    s.enter_pas('vinnujai')

    s.click_cb()
    input("Enter CAPTCHA in Chrome browser, then press ENTER here...")
    s.click_lg()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    assert 'Home' in driver.current_url


def test_placement():
    n = NewPlacementdriveApply(driver)

    n.click_placement()

    WebDriverWait(driver, 15).until(
        EC.url_contains('NewPlacementDrive')
    )

    assert 'NewPlacementDrive' in driver.current_url

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )


def test_proset():
    p = Profilesettings(driver)

    p.click_ps()

    WebDriverWait(driver, 15).until(
        EC.url_contains('ProfileSetting')
    )

    assert 'ProfileSetting' in driver.current_url

    p.scroll_down()

def test_edit():
    e = EditEducationalDetails(driver)

    e.click_EED()

    WebDriverWait(driver, 15).until(
        EC.url_contains('EducationDetails')
    )

    assert 'EducationDetails' in driver.current_url

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('ProfileSetting')
    )

    assert 'ProfileSetting' in driver.current_url


def test_contact():
    c = EditContactDetails(driver)

    c.click_ECD()

    WebDriverWait(driver, 15).until(
        EC.url_contains('ContactDetails')
    )

    c.click_yes()
    c.click_save()

    msg = c.verify_success()
    print("Success Message:", msg)

    assert msg == "Contact Details Updated Successfully"

    c.click_go_to_home()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    assert 'Home' in driver.current_url




def test_changepassword():

    p = Profilesettings(driver)
    p.click_ps()

    cp = ChangePassword(driver)
    cp.click_CP()

    cp.enter_current_password("vinnujai")
    cp.enter_new_password("vinnujai")

    cp.click_save()

    print("Change Password Save button clicked successfully")

    # Wait and close Change Password popup
    wait = WebDriverWait(
        driver,
        15,
        ignored_exceptions=(StaleElementReferenceException,)
    )

    cancel_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "ContentPlaceHolder1_btnCancel")
        )
    )
    cancel_button.click()
    print("Cancel button clicked successfully")

    # Click Go To Home
    home_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[@href='Home.aspx']")
        )
    )

    home_button.click()

    wait.until(EC.url_contains("Home"))

    print("Successfully navigated to Home")






def test_interview():

    print("Current URL:", driver.current_url)

    interview = InterviewSchedule(driver)
    interview.click_is()

    WebDriverWait(driver, 15).until(
        EC.url_to_be(
            'https://skillgun.com/Student/Interviews.aspx'
        )
    )

    assert driver.current_url == 'https://skillgun.com/Student/Interviews.aspx'

    print("Interview page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")




def test_applied():

    print("Current URL:", driver.current_url)

    applied = AppliedDrives(driver)
    applied.click_AD()

    WebDriverWait(driver, 15).until(
        EC.url_to_be(
            'https://skillgun.com/Student/AppliedDrives.aspx'
        )
    )

    assert driver.current_url == 'https://skillgun.com/Student/AppliedDrives.aspx'

    print("Applied Drives page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")

 
def test_attended():

    print("Current URL:", driver.current_url)

    attended = AttendedDrives(driver)
    attended.click_ATD()

    WebDriverWait(driver, 15).until(
        EC.url_to_be(
            'https://skillgun.com/Student/AttendedDriveDetails.aspx'
        )
    )

    assert driver.current_url == 'https://skillgun.com/Student/AttendedDriveDetails.aspx'

    print("Attended Drives page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")



def test_course():

    print("Current URL:", driver.current_url)

    course = CourseMaterials(driver)
    course.click_CM()

    WebDriverWait(driver, 15).until(
        EC.url_contains('CourseMaterial')
    )

    assert 'CourseMaterial' in driver.current_url

    print("Course Materials page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")


def test_model():

    print("Current URL:", driver.current_url)

    model = ModelResume(driver)
    model.click_MR()

    WebDriverWait(driver, 15).until(
        EC.url_contains('ModelResumes')
    )

    assert 'ModelResumes' in driver.current_url

    print("Model Resume page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")


def test_software():

    print("Current URL:", driver.current_url)

    software = SoftwareInstallation(driver)
    software.click_SI()

    WebDriverWait(driver, 15).until(
        EC.url_contains('SoftwareInstallation')
    )

    assert 'SoftwareInstallation' in driver.current_url

    print("Software Installation page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")

def test_coding():

    print("Current URL:", driver.current_url)

    coding = CodingTestResults(driver)
    coding.click_CTR()

    WebDriverWait(driver, 15).until(
        EC.url_contains('CodingTestResult')
    )

    assert 'CodingTestResult' in driver.current_url

    print("Coding Test Results page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")




def test_self():

    print("Current URL:", driver.current_url)

    self_intro = SelfIntroduction(driver)
    self_intro.click_SI()

    WebDriverWait(driver, 15).until(
        EC.url_contains('SelfIntroduction')
    )

    assert 'SelfIntroduction' in driver.current_url

    print("Self Introduction page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")


def test_upload():

    print("Current URL:", driver.current_url)

    upload = UploadCodingTestAnswerPapers(driver)
    upload.click_UCT()

    WebDriverWait(driver, 15).until(
        EC.url_contains('UploadCodingTestAnswerPapers')
    )

    assert 'UploadCodingTestAnswerPapers' in driver.current_url

    print("Upload Coding Test Answer Papers page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")


def test_qr():

    print("Current URL:", driver.current_url)

    qr = YourQRCode(driver)
    qr.click_YQC()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Student_QR_Code')
    )

    assert 'Student_QR_Code' in driver.current_url

    print("Your QR Code page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")


def test_display():

    print("Current URL:", driver.current_url)

    attendance = DisplayMyAttendance(driver)
    attendance.click_DMA()

    WebDriverWait(driver, 15).until(
        EC.url_contains('DisplayStudentAttendance')
    )

    assert 'DisplayStudentAttendance' in driver.current_url

    print("Display My Attendance page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")


def test_scheduled():

    print("Current URL:", driver.current_url)

    scheduled = ScheduledDriveTests(driver)
    scheduled.click_SDT()

    WebDriverWait(driver, 15).until(
        EC.url_contains('ScheduledDriveTests')
    )

    assert 'ScheduledDriveTests' in driver.current_url

    print("Scheduled Drive Tests page opened successfully")

    driver.back()

    WebDriverWait(driver, 15).until(
        EC.url_contains('Home')
    )

    print("Successfully returned to Home")
