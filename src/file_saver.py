import os.path
from abc import abstractmethod

import json
import os


class FileHandler:
    """Абстрактный класс для работы с вакансиями.
    Для сохранения вакансий в файл"""

    def __init__(self, filename):
        self.__filename = filename

    @abstractmethod
    def get_vacancies(self, **criteria):
        """Получение вакансий из файла"""
        pass

    @abstractmethod
    def save_vacancy(self):
        """Сохранение вакансий в файл"""
        pass

    @abstractmethod
    def update_vacancy(self):
        """Обновление вакансий в файле"""
        pass

    @abstractmethod
    def delete_vacancy(self):
        """Удаление вакансий из файла"""
        pass


class FileHandlerJSON(FileHandler):
    def __init__(self, filename="../data/vacancies.json"):
        super().__init__(filename)

    def get_vacancies(self, **criteria):
        """Получение вакансий из файла"""

        if not os.path.exists(self._FileHandler__filename):
            return []

        with open(self._FileHandler__filename, "r", encoding="utf-8") as f:
            vacancies = json.load(f)

        if criteria:
            filtered_vacancies = []
            for vacancie in vacancies.get("items"):
                for key, value in criteria.items():
                    if value in vacancie.get(key):
                        filtered_vacancies.append(vacancie)
            return filtered_vacancies
        return vacancies

    def save_vacancy(self, vacancies_list):
        """Сохранение вакансий в файл"""
        with open(self._FileHandler__filename, "w", encoding="utf-8") as f:
            json.dump(vacancies_list, f, ensure_ascii=False)

    def update_vacancy(self):
        """Обновление вакансий в файле"""
        pass

    def delete_vacancy(self):
        """Удаление вакансий из файла"""
        pass
