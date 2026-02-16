from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import Urls, TestData, UserActions

def test_go_to_personal_cabinet(driver): # Переход в личный кабинет после логина
    driver.get(Urls.MAIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.LOGIN_BUTTON_MAIN)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
    UserActions.click_js(driver, Locators.PERSONAL_CABINET_LINK)
    assert WebDriverWait(driver, 15).until(EC.url_to_be(Urls.PROFILE_URL))

def test_logout_from_personal_cabinet(driver): # Выход из личного кабинета и проверка переадресации на страницу входа
    driver.get(Urls.MAIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.LOGIN_BUTTON_MAIN)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
    UserActions.click_js(driver, Locators.PERSONAL_CABINET_LINK)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.LOGOUT_BUTTON)
    assert WebDriverWait(driver, 15).until(EC.url_to_be(Urls.LOGIN_URL))