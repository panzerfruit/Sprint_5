import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from selenium.webdriver.common.keys import Keys

class Urls: # Класс для хранения URL-адресов
    BASE_URL = "https://stellarburgers.education-services.ru"
    MAIN_URL = BASE_URL + "/"
    LOGIN_URL = BASE_URL + "/login"
    ACCOUNT_URL = BASE_URL + "/account"
    REGISTER_URL = BASE_URL + "/register"
    FORGOT_PASSWORD_URL = BASE_URL + "/forgot-password"
    PROFILE_URL = BASE_URL + "/account/profile"

class TestData: # Класс для хранения тестовых данных
    EMAIL = "artyomkarpets39676@ya.ru"
    PASSWORD = "rae2g9l6cs"

class DataGenerator: # Класс для генерации случайных данных
    
    @staticmethod
    def generate_email():
         return f"artyomkarpets39{random.randint(10000, 99999)}@ya.ru"
    
    @staticmethod # Генерация случайного пароля
    def generate_password(length=8):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    @staticmethod # Генерация случайного имени
    def generate_name():
        return f"Brooo{random.randint(10000, 99999)}"

class UserActions:
    
    @staticmethod # Клик через JavaScript с ожиданием
    def click_js(driver, locator):
        element = WebDriverWait(driver, 15).until(EC.presence_of_element_located(locator))
        driver.execute_script("arguments[0].click();", element)

    @staticmethod # Функция входа
    def perform_login(driver, email, password):
        WebDriverWait(driver, 15).until(EC.element_to_be_clickable(Locators.EMAIL_INPUT_LOGIN))
        driver.find_element(*Locators.EMAIL_INPUT_LOGIN).send_keys(email)
        driver.find_element(*Locators.PASSWORD_INPUT_LOGIN).send_keys(password)
        UserActions.click_js(driver, Locators.LOGIN_BUTTON)

    @staticmethod # Функция ожидания исчезновения оверлея
    def wait_for_no_overlay(driver):
        try:
            WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(Locators.MODAL_OVERLAY))
        except:
            pass

    @staticmethod # Функция заполнения формы регистрации
    def fill_registration_form(driver, name, email, password):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.NAME_INPUT))
        driver.find_element(*Locators.NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)    