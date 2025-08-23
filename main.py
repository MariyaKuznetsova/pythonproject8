from src.hh_api import HeadHunterAPI
from pprint import pprint
from src.vacancies import Vacancy
from src.utils import vacancies_from_json, add_vacancy
from src.file_saver import FileHandlerJSON


def user_interaction():
    """Функция для взаимодействия с пользователем"""
    platforms = ["HeadHunter"]
    hh_api = HeadHunterAPI()
    file_saver = FileHandlerJSON('./data/vacancies.json')
    search_query = str(input("Введите поисковый запрос: "))
    """Получение вакансий с hh_api по запросу"""
    hh_vacancies_all = hh_api.load_vacancies(search_query)
    hh_vacancies_all_s = {"items": hh_vacancies_all}
    """Сохранение вакансий с hh_api в файл"""
    file_saver.save_vacancy(hh_vacancies_all_s)
    per_page = int(input("Введите количество вакансий для вывода в топ N: "))
    filter_words = input("Введите ключевые слова для фильтрации вакансий: ")
    salary_range_from = int(input("Введите диапазон зарплат: от "))
    salary_range_to = int(input("до "))
    """Получение вакансий по ключевому слову из файла"""
    vacancies = file_saver.get_vacancies(name=filter_words)
    """Фильтрация вакансий по заданному диапазону зарплаты"""
    try:
        vacancies_avg_salary = []
        for vacanci in vacancies:

            if vacanci['salary'] is None:
                continue
            elif vacanci['salary']['to'] is not None and vacanci['salary']['from'] is not None:
                if vacanci['salary']['from'] >= salary_range_from and vacanci['salary']['to'] <= salary_range_to:
                    vacancies_avg_salary.append(vacanci)
                elif vacanci['salary']['from'] <= salary_range_from or vacanci['salary']['to'] >= salary_range_to:
                    continue
            elif vacanci['salary']['to'] is None:
                if vacanci['salary']['from'] >= salary_range_from and vacanci['salary']['from'] <= salary_range_to:
                    vacancies_avg_salary.append(vacanci)
                elif vacanci['salary']['from'] <= salary_range_from:
                    continue
                elif vacanci['salary']['from'] >= salary_range_to:
                    continue
            elif vacanci['salary']['from'] is None:
                if salary_range_from <= vacanci['salary']['to'] <= salary_range_to:
                    vacancies_avg_salary.append(vacanci)
                elif vacanci['salary']['to'] >= salary_range_to:
                    continue
                elif vacanci['salary']['to'] <= salary_range_from:
                    continue
            else:
                continue

    except Exception:
        print("Вакансии не найдены")
    """Получение Топ-N вакансий"""
    vacancies_page = vacancies_avg_salary[:per_page]
    #pprint(vacancies_page)
    """Преобразование полученного списка вакансий в список Vacancy"""
    vacancies_list = vacancies_from_json(vacancies_page)
    if vacancies_list == []:
        print("Вакансии не найдены")
    else:
        pprint(vacancies_list)

    vacancy = Vacancy("Python Developer", "<https://hh.ru/vacancy/123456>", "100 000-150 000 руб.",
                      "Требования: опыт работы от 3 лет...", "Тольятти")

    """Добавление вакансии в список Vacancy"""
    vacancy_new = add_vacancy(vacancies_list, vacancy)

    #pprint(vacancy_new)
    vacancy_new.remove(vacancy)
    """Удаление вакансии из списка Vacancy"""
    #pprint(vacancy_new)

if __name__ == "__main__":
    user_interaction()
