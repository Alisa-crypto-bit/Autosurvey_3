"""
Фикстуры для pytest
"""
import pytest
from selenium.webdriver import Chrome
from utils.browser_factory import BrowserFactory


@pytest.fixture
def browser():
    """Фикстура для создания браузера"""
    factory = BrowserFactory(headless=False)  # Можно изменить на True для CI/CD
    driver = factory.create_driver()
    yield driver
    factory.close_driver(driver)


@pytest.fixture
def survey_page(browser):
    """Фикстура для создания страницы опроса"""
    from pages.survey_page import SurveyPage
    page = SurveyPage(browser)
    return page