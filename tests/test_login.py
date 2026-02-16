from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import Urls, TestData, UserActions

def test_login_from_main(driver): # Тест входа с главной страницы
    driver.get(Urls.MAIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.LOGIN_BUTTON_MAIN)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"

def test_login_from_personal_cabinet(driver): # Тест входа через личный кабинет
    driver.get(Urls.MAIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.PERSONAL_CABINET_LINK)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"

def test_login_from_registration_form(driver): # Тест входа из формы регистрации
    driver.get(Urls.REGISTER_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.LOGIN_LINK_IN_REGISTER)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"

def test_login_from_recovery_form(driver): # Тест входа из формы восстановления пароля
    driver.get(Urls.LOGIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.RECOVERY_LINK_IN_LOGIN)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.LOGIN_LINK_IN_RECOVERY)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON)).is_displayed(), "Вход не удался"