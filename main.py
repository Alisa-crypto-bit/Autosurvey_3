"""
Основной модуль для запуска автоматизированного заполнения опросов
"""
import time
import logging
from utils.browser_factory import BrowserFactory
from pages.survey_page import SurveyPage
from utils.data_generator import SurveyDataGenerator
from config.constants import SURVEY_URL, TIMEOUTS

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('survey_automation.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def run_survey_automation(surveys_count: int = 17):
    """
    Запускает автоматизированное заполнение опросов

    Args:
        surveys_count: Количество опросов для заполнения
    """
    logger.info(f"Запуск автоматизации заполнения опросов. Количество: {surveys_count}")

    # Инициализация
    factory = BrowserFactory(headless=False)
    driver = factory.create_driver()
    survey_page = SurveyPage(driver)
    data_gen = SurveyDataGenerator()

    try:
        for survey_num in range(1, surveys_count + 1):
            logger.info(f"Начало заполнения опроса #{survey_num}")

            # Генерация данных
            demo_data = data_gen.generate_demographic_data()
            logger.info(f"Сгенерированы данные: {demo_data}")

            # Загрузка и заполнение страницы
            survey_page.load(SURVEY_URL)
            survey_page.select_location()
            survey_page.select_gender(demo_data['gender'])
            survey_page.select_age_group(demo_data['age_group'])

            # Дополнительные поля
            employment = data_gen.generate_employment_data(demo_data['age_group'])
            survey_page.select_employment(employment)

            children = data_gen.generate_children_data(demo_data['age_group'])
            # Здесь можно добавить метод для выбора количества детей

            # Ожидание перед отправкой
            wait_time = TIMEOUTS["age_specific"].get(demo_data['age_group'], 60)
            logger.info(f"Ожидание {wait_time} секунд...")
            time.sleep(wait_time)

            # Отправка формы
            survey_page.submit()
            logger.info(f"Опрос #{survey_num} отправлен")

            # Если не последний опрос, начинаем новый
            if survey_num < surveys_count:
                time.sleep(TIMEOUTS["long"])
                survey_page.start_new_survey()

    except Exception as e:
        logger.error(f"Произошла ошибка: {str(e)}")
        # Можно сделать скриншот при ошибке
        driver.save_screenshot(f"error_survey_{survey_num}.png")

    finally:
        logger.info("Завершение работы. Закрытие браузера...")
        factory.close_driver(driver)
        logger.info("Работа завершена успешно!")


if __name__ == "__main__":
    # Можно передать количество опросов как аргумент
    import sys

    count = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    run_survey_automation(count)