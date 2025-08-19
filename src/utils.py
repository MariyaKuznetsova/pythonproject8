from typing import List, Dict, Any
from src.vacancies import Vacancy
from src.hh_api import HeadHunterAPI

vacancies = HeadHunterAPI()


def vacancies_from_json(vacancies: List[Dict[str, Any]]):
    """Преобразует список словарей в список объектов Vacancy"""
    data = []
    for item in vacancies:
        name = item["name"]
        url = item["url"]
        description = item["description"]
        city = item["city"]
        salary = item["salary"]
        if salary is not None and salary["from"] is not None:
            if salary["from"] is not None and salary["to"] is not None:
                if salary["from"] == salary["to"]:
                    salary = f"{salary["from"]} {salary["currency"]}"
                else:
                    salary = f"{salary["from"]}-{salary["to"]} {salary["currency"]}"
            elif salary["from"] is not None and salary["to"] is None:
                salary = f"{salary["from"]} {salary["currency"]}"
            elif salary["from"] is None and salary["to"] is not None:
                salary = f"{salary["to"]} {salary["currency"]}"
        elif salary is None:
            salary = "Зарплата не указана"

        vacancy = Vacancy(name, url, salary, description, city)

        data.append(vacancy)

    return data


def add_vacancy(vacancies_list: List[List], vacancy):
    """Добавляет в список словарей список объектов Vacancy"""
    vacancies_list.append(vacancy)
    return vacancies_list
