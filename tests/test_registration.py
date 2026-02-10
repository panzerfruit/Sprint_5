from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import generate_email, generate_password, generate_name

BASE_URL = "https://stellarburgers.education-services.ru"

def test_successful_registration(driver): # Успешная регистрация
    driver.get(f"{BASE_URL}/register")
    
    # Ввод данных
    name = generate_name()  # Генерация случайного имени
    driver.find_element(*Locators.NAME_INPUT).send_keys(name)
    email = generate_email()  # Генерация уникального email
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    password = generate_password(10)  # Генерация пароля больше 6 символов
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    
    # Нажатие на кнопку регистрации
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    
    # Ожидание перенаправления на login
    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url, "Нет перенаправления на страницу входа после регистрации"

def test_invalid_password_registration(driver): # Регистрация с некорректным паролем (меньше 6 символов)
    driver.get(f"{BASE_URL}/register")
    
    # Ввод данных с коротким паролем
    driver.find_element(*Locators.NAME_INPUT).send_keys("Test User")
    email = generate_email()
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    password = generate_password(5)  # Генерация пароля меньше 6 символов
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    
    # Клик по регистрации
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    
    # Проверка ошибки
    error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.PASSWORD_ERROR))
    assert error.is_displayed(), "Ошибка некорректного пароля не отображается"
