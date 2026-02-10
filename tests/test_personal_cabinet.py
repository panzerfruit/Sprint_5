from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from tests.test_login import perform_login

BASE_URL = "https://stellarburgers.education-services.ru"

def test_go_to_personal_cabinet(driver): # Переход в личный кабинет после логина
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON_MAIN))
    driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
    perform_login(driver, Locators.EMAIL_INPUT_LOGIN, Locators.PASSWORD_INPUT_LOGIN, Locators.LOGIN_BUTTON)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.PERSONAL_CABINET_LINK))
    driver.find_element(*Locators.PERSONAL_CABINET_LINK).click()
    WebDriverWait(driver, 10).until(EC.url_contains("/account/profile"))
    assert "/account/profile" in driver.current_url


def test_logout_from_personal_cabinet(driver): # Выход из личного кабинета и проверка редиректа на страницу входа
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON_MAIN))
    driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
    perform_login(driver, Locators.EMAIL_INPUT_LOGIN, Locators.PASSWORD_INPUT_LOGIN, Locators.LOGIN_BUTTON)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.PERSONAL_CABINET_LINK))
    driver.find_element(*Locators.PERSONAL_CABINET_LINK).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.LOGOUT_BUTTON))
    driver.find_element(*Locators.LOGOUT_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url