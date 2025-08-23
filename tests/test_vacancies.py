import pytest
from src.vacancies import Vacancy


@pytest.fixture
def product_vacancy():
    return Vacancy(
        "Python Developer",
        "<https://hh.ru/vacancy/123456>",
        "100 000-150 000 руб.",
        "Требования: опыт работы от 3 лет...",
        "Тольятти",
    )


def test_vacancy(product_vacancy):
    assert product_vacancy.name == "Python Developer"
    assert product_vacancy.url == "<https://hh.ru/vacancy/123456>"
    assert product_vacancy.salary == "100 000-150 000 руб."
    assert product_vacancy.description == "Требования: опыт работы от 3 лет..."
    assert product_vacancy.city == "Тольятти"
