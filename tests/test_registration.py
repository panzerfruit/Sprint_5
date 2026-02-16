from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from locators import Locators
from helpers import Urls, DataGenerator, UserActions

def test_successful_registration(driver): # Успешная регистрация с валидными данными
    driver.get(Urls.REGISTER_URL)
    UserActions.wait_for_no_overlay(driver)
    name = DataGenerator.generate_name()
    email = DataGenerator.generate_email()
    password = DataGenerator.generate_password(10)
    UserActions.fill_registration_form(driver, name, email, password)
    UserActions.click_js(driver, Locators.REGISTER_BUTTON)
    assert WebDriverWait(driver, 15).until(EC.url_to_be(Urls.LOGIN_URL))


def test_invalid_password_registration(driver): # Ошибка регистрации с паролем менее 6 символов
    driver.get(Urls.REGISTER_URL)
    UserActions.wait_for_no_overlay(driver)
    name = DataGenerator.generate_name()
    email = DataGenerator.generate_email()
    short_password = DataGenerator.generate_password(5)
    UserActions.fill_registration_form(driver, name, email, short_password)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(Keys.TAB)
    UserActions.click_js(driver, Locators.REGISTER_BUTTON)
    assert WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.PASSWORD_ERROR)).is_displayed()