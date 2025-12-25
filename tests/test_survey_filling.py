"""
Тесты для автоматизированного заполнения опросов
"""
import time
import pytest
from config.constants import SURVEY_URL
from utils.data_generator import SurveyDataGenerator


class TestSurveyFilling:
    """Тесты для заполнения опроса"""

    @pytest.mark.smoke
    def test_survey_page_loads(self, survey_page):
        """Тест загрузки страницы опроса"""
        survey_page.load(SURVEY_URL)
        assert survey_page.is_page_loaded(), "Страница опроса не загрузилась"

    @pytest.mark.regression
    def test_complete_single_survey(self, survey_page):
        """Тест заполнения одного опроса"""
        # Генерируем тестовые данные
        data_gen = SurveyDataGenerator()
        demo_data = data_gen.generate_demographic_data()

        # Заполняем опрос
        survey_page.load(SURVEY_URL)
        survey_page.select_location()
        survey_page.select_gender(demo_data['gender'])
        survey_page.select_age_group(demo_data['age_group'])

        # Выбираем занятость на основе возраста
        employment = data_gen.generate_employment_data(demo_data['age_group'])
        survey_page.select_employment(employment)

        # Проверяем, что мы на странице опроса
        assert survey_page.is_page_loaded(), "Страница опроса не загружена после заполнения"

    @pytest.mark.performance
    @pytest.mark.parametrize("survey_count", [3])  # Для тестов используем 3 вместо 17
    def test_multiple_surveys(self, survey_page, survey_count):
        """Тест заполнения нескольких опросов"""
        data_gen = SurveyDataGenerator()

        for i in range(survey_count):
            # Генерируем данные для каждого опроса
            demo_data = data_gen.generate_demographic_data()

            # Заполняем опрос
            survey_page.load(SURVEY_URL)
            survey_page.select_location()
            survey_page.select_gender(demo_data['gender'])
            survey_page.select_age_group(demo_data['age_group'])

            employment = data_gen.generate_employment_data(demo_data['age_group'])
            survey_page.select_employment(employment)

            # Ждем в зависимости от возраста
            age_wait_times = {
                '18_24': 95, '25_34': 103, '35_44': 111,
                '45_54': 117, '55_64': 127, '65_plus': 138
            }
            wait_time = age_wait_times.get(demo_data['age_group'], 60)
            time.sleep(wait_time / 10)  # Уменьшаем для тестов

            # Отправляем форму
            survey_page.submit()
            time.sleep(2)

            print(f"Завершен опрос {i + 1}/{survey_count}")

            # Если не последний опрос, начинаем новый
            if i < survey_count - 1:
                survey_page.start_new_survey()

    @pytest.mark.data_quality
    def test_data_generator(self):
        """Тест генератора данных"""
        data_gen = SurveyDataGenerator()

        # Генерируем несколько наборов данных
        for _ in range(10):
            demo_data = data_gen.generate_demographic_data()

            # Проверяем, что все необходимые поля присутствуют
            assert 'age_group' in demo_data
            assert 'gender' in demo_data
            assert 'location' in demo_data

            # Проверяем допустимые значения
            assert demo_data['age_group'] in ['18_24', '25_34', '35_44', '45_54', '55_64', '65_plus']
            assert demo_data['gender'] in ['male', 'female']
            assert demo_data['location'] == 'region'