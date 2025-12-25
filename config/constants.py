"""
Конфигурационные константы для проекта
"""

# URL формы
SURVEY_URL = "https://forms.yandex.ru/u/6549a750eb614615820849ae/"

# XPATH элементов
XPATHS = {
    # Демографические вопросы
    "age_18_24": '//*[@id="root"]/div/main/form/div/div[4]/div/div[1]/label[1]',
    "age_25_34": '//*[@id="root"]/div/main/form/div/div[4]/div/div[1]/label[2]',
    "age_35_44": '//*[@id="root"]/div/main/form/div/div[4]/div/div[1]/label[3]',
    "age_45_54": '//*[@id="root"]/div/main/form/div/div[4]/div/div[1]/label[4]',
    "age_55_64": '//*[@id="root"]/div/main/form/div/div[4]/div/div[1]/label[5]',
    "age_65_plus": '//*[@id="root"]/div/main/form/div/div[4]/div/div[1]/label[6]',

    "gender_male": '//*[@id="root"]/div/main/form/div/div[3]/div/div[1]/label[1]',
    "gender_female": '//*[@id="root"]/div/main/form/div/div[3]/div/div[1]/label[2]',

    "location_region": '//*[@id="root"]/div/main/form/div/div[2]/div/div[1]/label[3]',

    # Статус занятости
    "employed": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[1]',
    "unemployed": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[2]',
    "student": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[3]',
    "homemaker": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[4]',
    "retired": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[5]',
    "self_employed": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[6]',
    "entrepreneur": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[7]',
    "other_status": '//*[@id="root"]/div/main/form/div/div[5]/div/div[1]/label[8]',

    # Кнопка отправки
    "submit_button": '#root > div > main > form > div > div.SurveyPage-Buttons > button',
    "new_survey_link": '//*[@id="root"]/div/main/div/section[1]/div/a'
}

# Веса для рандомизации
WEIGHTS = {
    "gender": [40, 60],  # мужчины, женщины
    "age_groups": [10, 20, 25, 20, 15, 10],
    # ... остальные веса
}

# Таймауты
TIMEOUTS = {
    "short": 0.5,
    "medium": 1,
    "long": 10,
    "age_specific": {
        "18_24": 95,
        "25_34": 103,
        "35_44": 111,
        "45_54": 117,
        "55_64": 127,
        "65_plus": 138
    }
}