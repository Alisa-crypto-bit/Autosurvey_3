"""
Page Object Model для страницы опроса
"""
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.constants import XPATHS, TIMEOUTS


class SurveyPage:
    """Класс для взаимодействия со страницей опроса"""

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self, url: str):
        """Загружает страницу опроса"""
        self.driver.get(url)
        self.wait.until(
            EC.presence_of_element_located((By.XPATH, XPATHS["location_region"]))
        )

    def select_location(self):
        """Выбирает местоположение (регион)"""
        element = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, XPATHS["location_region"]))
        )
        element.click()
        time.sleep(TIMEOUTS["medium"])

    def select_gender(self, gender: str):
        """Выбирает пол"""
        xpath = XPATHS[f"gender_{gender}"]
        element = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        element.click()
        time.sleep(TIMEOUTS["medium"])

    def select_age_group(self, age_group: str):
        """Выбирает возрастную группу"""
        xpath = XPATHS[f"age_{age_group}"]
        element = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        element.click()
        time.sleep(TIMEOUTS["short"])

    def select_employment(self, employment_type: str):
        """Выбирает статус занятости"""
        xpath = XPATHS[employment_type]
        element = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        element.click()
        time.sleep(TIMEOUTS["short"])

    def submit(self):
        """Отправляет заполненную форму"""
        element = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, XPATHS["submit_button"]))
        )
        element.click()

    def start_new_survey(self):
        """Начинает новый опрос"""
        element = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, XPATHS["new_survey_link"]))
        )
        element.click()
        time.sleep(TIMEOUTS["long"])

    def is_page_loaded(self) -> bool:
        """Проверяет, загружена ли страница опроса"""
        try:
            self.wait.until(
                EC.presence_of_element_located((By.XPATH, XPATHS["location_region"]))
            )
            return True
        except:
            return False