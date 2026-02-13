import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Фикстура для создания и закрытия браузера Chrome под каждый тест
@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()