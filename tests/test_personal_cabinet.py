from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import MAIN_URL, PROFILE_URL, LOGIN_URL, EMAIL, PASSWORD, perform_login, click_js, wait_for_no_overlay

def test_go_to_personal_cabinet(driver): # Переход в личный кабинет после логина
    driver.get(MAIN_URL)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.LOGIN_BUTTON_MAIN)
    wait_for_no_overlay(driver)
    perform_login(driver, EMAIL, PASSWORD)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
    click_js(driver, Locators.PERSONAL_CABINET_LINK)
    assert WebDriverWait(driver, 15).until(EC.url_to_be(PROFILE_URL))

def test_logout_from_personal_cabinet(driver): # Выход из личного кабинета и проверка переадресации на страницу входа
    driver.get(MAIN_URL)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.LOGIN_BUTTON_MAIN)
    wait_for_no_overlay(driver)
    perform_login(driver, EMAIL, PASSWORD)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
    click_js(driver, Locators.PERSONAL_CABINET_LINK)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.LOGOUT_BUTTON)
    assert WebDriverWait(driver, 15).until(EC.url_to_be(LOGIN_URL))