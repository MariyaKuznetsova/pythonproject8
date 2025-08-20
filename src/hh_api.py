from abc import ABC, abstractmethod
from typing import List, Dict
import requests
from pprint import pprint


class AbstractJobParserAPI(ABC):
    """Абстрактный класс для работы с API сервисами с вакансиями.
    Обязывает реализовывать подключение к API и получения вакансий"""

    @abstractmethod
    def _connect(self):
        """Метод подключения к API"""
        pass

    @abstractmethod
    def load_vacancies(self, keyword: str) -> List[Dict]:
        """Метод получения вакансий по ключевому слову"""
        pass


class HeadHunterAPI(AbstractJobParserAPI):
    """Класс для работы с API hh.ru"""

    def __init__(self, base_url: str = "https://api.hh.ru/vacancies"):
        self.__base_url = base_url

    def _connect(self):
        """Метод подключения к API"""
        response = requests.get(self.__base_url)
        print(response.status_code)
        return response.json()

    def load_vacancies(self, keyword: str) -> List[Dict]:
        """Метод получения вакансий по ключевому слову"""
        self._connect()
        params = {"text": keyword, "area": 212}

        response = requests.get(self.__base_url, params=params)
        vacansies = response.json().get("items", [])
        return [
            {
                "name": vacansie["name"],
                "salary": vacansie["salary"],
                "url": vacansie["url"],
                "description": vacansie["snippet"]["responsibility"],
                "city": vacansie["area"]["name"],
            }
            for vacansie in vacansies
        ]


if __name__ == "__main__":
    hh_api = HeadHunterAPI()
    search_query = str(input("Введите поисковый запрос: "))
    per_page = int(input("Введите количество вакансий для вывода в топ N: "))
    hh_vacancies = hh_api.load_vacancies(search_query)
    pprint(hh_vacancies)
