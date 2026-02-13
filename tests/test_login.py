from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import MAIN_URL, REGISTER_URL, LOGIN_URL, EMAIL, PASSWORD, perform_login, click_js, wait_for_no_overlay

def test_login_from_main(driver): # Тест входа с главной страницы
    driver.get(MAIN_URL)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.LOGIN_BUTTON_MAIN)
    wait_for_no_overlay(driver)
    perform_login(driver, EMAIL, PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"

def test_login_from_personal_cabinet(driver): # Тест входа через личный кабинет
    driver.get(MAIN_URL)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.PERSONAL_CABINET_LINK)
    wait_for_no_overlay(driver)
    perform_login(driver, EMAIL, PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"

def test_login_from_registration_form(driver): # Тест входа из формы регистрации
    driver.get(REGISTER_URL)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.LOGIN_LINK_IN_REGISTER)
    wait_for_no_overlay(driver)
    perform_login(driver, EMAIL, PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"

def test_login_from_recovery_form(driver): # Тест входа из формы восстановления пароля
    driver.get(LOGIN_URL)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.RECOVERY_LINK_IN_LOGIN)
    wait_for_no_overlay(driver)
    click_js(driver, Locators.LOGIN_LINK_IN_RECOVERY)
    wait_for_no_overlay(driver)
    perform_login(driver, EMAIL, PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"