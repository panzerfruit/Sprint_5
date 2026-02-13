from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import (REGISTER_URL, LOGIN_URL, generate_email, generate_password, generate_name, click_js, wait_for_no_overlay, fill_registration_form, Keys)

def test_successful_registration(driver): # Успешная регистрация с валидными данными

    driver.get(REGISTER_URL)
    wait_for_no_overlay(driver)
    name = generate_name()
    email = generate_email()
    password = generate_password(10)
    fill_registration_form(driver, name, email, password)
    click_js(driver, Locators.REGISTER_BUTTON)
    WebDriverWait(driver, 15).until(EC.url_to_be(LOGIN_URL))
    assert driver.current_url == LOGIN_URL


def test_invalid_password_registration(driver): # Ошибка регистрации с паролем менее 6 символов
    driver.get(REGISTER_URL)
    wait_for_no_overlay(driver)
    name = generate_name()
    email = generate_email()
    short_password = generate_password(5)
    fill_registration_form(driver, name, email, short_password)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(Keys.TAB) # Снимаем фокус для валидации
    click_js(driver, Locators.REGISTER_BUTTON)
    error = WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.PASSWORD_ERROR))
    assert error.is_displayed()