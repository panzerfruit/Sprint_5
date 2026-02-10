from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

BASE_URL = "https://stellarburgers.education-services.ru"
EMAIL = "artyomkarpets39676@ya.ru"
PASSWORD = "rae2g9l6cs"

def perform_login(driver, email, password): # Функция входа
    driver.find_element(*Locators.EMAIL_INPUT_LOGIN).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT_LOGIN).send_keys(password)
    driver.find_element(*Locators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
    assert driver.find_element(*Locators.ORDER_BUTTON).is_displayed(), "Вход не удался"


def test_login_from_main(driver): # Тест входа с главной страницы
    driver.get(BASE_URL)
    driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
    perform_login(driver, EMAIL, PASSWORD)


def test_login_from_personal_cabinet(driver): # Тест входа через личный кабинет
    driver.get(BASE_URL)
    driver.find_element(*Locators.PERSONAL_CABINET_LINK).click()
    perform_login(driver, EMAIL, PASSWORD)


def test_login_from_registration_form(driver): # Тест входа из формы регистрации
    driver.get(f"{BASE_URL}/register")
    driver.find_element(*Locators.LOGIN_LINK_IN_REGISTER).click()
    perform_login(driver, EMAIL, PASSWORD)


def test_login_from_recovery_form(driver): # Тест входа из формы восстановления пароля
    new_password = "3284e7fd-1628-475c-83b2-a9d1b0f5e2a7"
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.LOGIN_BUTTON_MAIN))
    driver.find_element(*Locators.PERSONAL_CABINET_LINK).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.RECOVERY_LINK_IN_LOGIN))
    driver.find_element(*Locators.RECOVERY_LINK_IN_LOGIN).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT_FORGOT))
    driver.find_element(*Locators.EMAIL_INPUT_FORGOT).send_keys(EMAIL)
    driver.find_element(*Locators.FORGOT_PASSWORD_RESTORE_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.RESET_PASSWORD_CODE_INPUT))
    code = "55501234"
    driver.find_element(*Locators.RESET_PASSWORD_CODE_INPUT).send_keys(code)
    driver.find_element(*Locators.RESET_PASSWORD_INPUT).send_keys(new_password)
    WebDriverWait(driver, 150)
    driver.find_element(*Locators.RESET_PASSWORD_SAVE_BUTTON).click()