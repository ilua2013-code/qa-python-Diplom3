import pytest
from selenium import webdriver
import requests
from faker import Faker
from url import Url
from pages.base_pages import BasePage

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")

@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("--browser")
    
    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Браузер {browser_name} не поддерживается")
    
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def created_user():
    """Фикстура создания пользователя через API"""
    fake = Faker(locale='ru_RU')
    user_data = {
        "email": fake.email(),
        "password": fake.password(),
        "name": fake.first_name()
    }
    
    # Создание пользователя
    response_create = requests.post(f'{Url.create_user}', json=user_data)
    print(f"Создание пользователя: {response_create.status_code}")
    
    return user_data

@pytest.fixture
def logged_in_browser(browser, created_user):
    """Фикстура для авторизации через UI"""
    # Открываем главную страницу
    browser.get(Url.url_page)
    base_page = BasePage(browser)
    base_page.login(created_user["email"], created_user["password"])
    yield browser