class Vacancy:
    """Класс для работы с вакансиями"""

    def __init__(self, name: str, url: str, salary: str | int, description: str, city: str):
        self.name = name
        self.url = url
        self.salary = salary
        self.description = description
        self.city = city

    def __repr__(self):
        return f"['{self.name}', '{self.url}', '{self.salary}', '{self.description}', '{self.city}']"


if __name__ == "__main__":

    # Пример работы контструктора класса с одной вакансией
    vacancy = Vacancy(
        "Python Developer",
        "<https://hh.ru/vacancy/123456>",
        "100 000-150 000 руб.",
        "Требования: опыт работы от 3 лет...",
        "Тольятти",
    )
    print(vacancy)
