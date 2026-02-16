from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import Locators
from helpers import Urls, TestData, UserActions

def test_go_to_constructor_from_cabinet_via_link(driver): # Переход по клику на "Конструктор" из личного кабинета
    driver.get(Urls.LOGIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
    UserActions.click_js(driver, Locators.PERSONAL_CABINET_LINK)
    WebDriverWait(driver, 15).until(EC.url_contains(Urls.ACCOUNT_URL))
    UserActions.click_js(driver, Locators.CONSTRUCTOR_LINK)
    assert WebDriverWait(driver, 15).until(EC.url_to_be(Urls.MAIN_URL))

def test_go_to_constructor_from_cabinet_via_logo(driver): # Переход по клику на логотип Stellar Burgers из личного кабинета
    driver.get(Urls.LOGIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.perform_login(driver, TestData.EMAIL, TestData.PASSWORD)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
    UserActions.click_js(driver, Locators.PERSONAL_CABINET_LINK)
    WebDriverWait(driver, 15).until(EC.url_contains(Urls.ACCOUNT_URL))
    UserActions.click_js(driver, Locators.LOGO)
    assert WebDriverWait(driver, 15).until(EC.url_to_be(Urls.MAIN_URL))

def test_constructor_section_sauces(driver): # Переход по клику на вкладку "Соусы" в конструкторе
    driver.get(Urls.MAIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.SAUCES_TAB)
    assert WebDriverWait(driver, 15).until(lambda d: d.find_element(*Locators.CURRENT_TAB).text == "Соусы")

def test_constructor_section_fillings(driver): # Переход по клику на вкладку "Начинки" в конструкторе
    driver.get(Urls.MAIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.FILLINGS_TAB)
    assert WebDriverWait(driver, 15).until(lambda d: d.find_element(*Locators.CURRENT_TAB).text == "Начинки")

def test_constructor_section_buns(driver): # Переход по клику на вкладку "Булки" в конструкторе
    driver.get(Urls.MAIN_URL)
    UserActions.wait_for_no_overlay(driver)
    UserActions.click_js(driver, Locators.SAUCES_TAB)
    WebDriverWait(driver, 15).until(lambda d: d.find_element(*Locators.CURRENT_TAB).text == "Соусы")
    UserActions.click_js(driver, Locators.BUNS_TAB)
    assert WebDriverWait(driver, 15).until(lambda d: d.find_element(*Locators.CURRENT_TAB).text == "Булки")