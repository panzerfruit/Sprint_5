from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from tests.test_login import perform_login

BASE_URL = "https://stellarburgers.education-services.ru"

def click_js(driver, locator):
    element = WebDriverWait(driver, 15).until(EC.presence_of_element_located(locator))
    driver.execute_script("arguments[0].click();", element)

def test_go_to_constructor_from_cabinet_via_link(driver): # Переход по клику на «Конструктор» из личного кабинета
    driver.get(f"{BASE_URL}/login")
    perform_login(driver, Locators.EMAIL_INPUT_LOGIN, Locators.PASSWORD_INPUT_LOGIN, Locators.LOGIN_BUTTON)
    click_js(driver, Locators.PERSONAL_CABINET_LINK)
    WebDriverWait(driver, 15).until(EC.url_contains("/account"))
    click_js(driver, Locators.CONSTRUCTOR_LINK)
    WebDriverWait(driver, 15).until(EC.url_to_be(BASE_URL + "/"))
    assert driver.current_url == BASE_URL + "/"

def test_go_to_constructor_from_cabinet_via_logo(driver): # Переход по клику на логотип Stellar Burgers из личного кабинета
    driver.get(f"{BASE_URL}/login")
    perform_login(driver, Locators.EMAIL_INPUT_LOGIN, Locators.PASSWORD_INPUT_LOGIN, Locators.LOGIN_BUTTON)
    click_js(driver, Locators.PERSONAL_CABINET_LINK)
    WebDriverWait(driver, 15).until(EC.url_contains("/account"))
    click_js(driver, Locators.LOGO)
    WebDriverWait(driver, 15).until(EC.url_to_be(BASE_URL + "/"))
    assert driver.current_url == BASE_URL + "/"

def test_constructor_sections(driver): # Переход по клику на вкладки «Булки», «Соусы», «Начинки» в конструкторе
    driver.get(BASE_URL)
    
    # Переход к Соусам
    driver.find_element(*Locators.SAUCES_TAB).click()
    WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(Locators.CURRENT_TAB, "Соусы"))
    assert "Соусы" in driver.find_element(*Locators.CURRENT_TAB).text
    
    # Переход к Начинкам
    driver.find_element(*Locators.FILLINGS_TAB).click()
    WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(Locators.CURRENT_TAB, "Начинки"))
    assert "Начинки" in driver.find_element(*Locators.CURRENT_TAB).text
    
    # Переход к Булкам
    driver.find_element(*Locators.BUNS_TAB).click()
    WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element(Locators.CURRENT_TAB, "Булки"))
    assert "Булки" in driver.find_element(*Locators.CURRENT_TAB).text