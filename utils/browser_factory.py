"""
Фабрика для управления браузером
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


class BrowserFactory:
    """Класс для управления браузером"""

    def __init__(self, headless=False):
        self.headless = headless

    def create_driver(self):
        """Создает и возвращает экземпляр драйвера Chrome"""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(10)
        return driver

    @staticmethod
    def close_driver(driver):
        """Закрывает драйвер"""
        if driver:
            driver.quit()