"""
Генератор тестовых данных для опроса
"""
import random
from typing import Dict, Any
from config.constants import WEIGHTS


class SurveyDataGenerator:
    """Генерирует реалистичные данные для заполнения опроса"""

    @staticmethod
    def generate_demographic_data() -> Dict[str, Any]:
        """Генерирует демографические данные"""
        age_group = random.choices(
            ['18_24', '25_34', '35_44', '45_54', '55_64', '65_plus'],
            weights=WEIGHTS["age_groups"]
        )[0]

        gender = random.choices(
            ['male', 'female'],
            weights=WEIGHTS["gender"]
        )[0]

        return {
            'age_group': age_group,
            'gender': gender,
            'location': 'region'  # Всегда выбираем регион
        }

    @staticmethod
    def generate_employment_data(age_group: str) -> str:
        """Генерирует данные о занятости на основе возраста"""
        weights_map = {
            '18_24': [20, 10, 50, 2, 0, 10, 2, 6],
            '25_34': [45, 5, 20, 12, 0, 10, 2, 6],
            '35_44': [50, 6, 10, 15, 5, 9, 5, 1],
            '45_54': [50, 5, 5, 14, 10, 8, 3, 5],
            '55_64': [25, 13, 1, 20, 28, 8, 5, 3],
            '65_plus': [10, 5, 0.0002, 20, 60, 1, 1, 3]
        }

        employment_options = [
            'employed', 'unemployed', 'student', 'homemaker',
            'retired', 'self_employed', 'entrepreneur', 'other_status'
        ]

        return random.choices(
            employment_options,
            weights=weights_map.get(age_group, [25] * 8)
        )[0]

    @staticmethod
    def generate_children_data(age_group: str) -> str:
        """Генерирует данные о количестве детей"""
        weights_map = {
            '18_24': [50, 30, 20, 0],
            '25_34': [30, 30, 30, 10],
            '35_44': [40, 50, 5, 5],
            '45_54': [30, 25, 35, 10],
            '55_64': [10, 20, 40, 30],
            '65_plus': [5, 20, 30, 45]
        }

        children_options = ['0', '1', '2', '3+']
        return random.choices(
            children_options,
            weights=weights_map.get(age_group, [25] * 4)
        )[0]