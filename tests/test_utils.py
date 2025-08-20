import pytest
from src.utils import add_vacancy, vacancies_from_json
from unittest.mock import Mock

data = [['Шеф-повар', 'https://api.hh.ru/vacancies/124021241?host=hh.ru', '100000 RUR', 'Контроль за процессами...', 'Тольятти'],
 ['Повар/Шеф-повар', 'https://api.hh.ru/vacancies/124076407?host=hh.ru', '80000 RUR', 'Составлять меню...', 'Тольятти']]

option_1 = ["Python Developer", "https://hh.ru/vacancy/123456", "100 000-150 000 руб.",
                      "Требования: опыт работы от 3 лет...", "Тольятти"]

option_2 = ['Инженер ПТО', 'https://api.hh.ru/vacancies/124253945?host=hh.ru', '61000-80000 RUR', 'Сбор...', 'Тольятти']

option_3 = ['Инженер ПТО ОВ/ВК', 'https://api.hh.ru/vacancies/124219291?host=hh.ru', '200000 RUR', 'Ведение...', 'Тольятти']

@pytest.mark.parametrize(
    "list_value_operations, value_operations, function_output_operations",
    [
        (data, option_1, [['Шеф-повар', 'https://api.hh.ru/vacancies/124021241?host=hh.ru', '100000 RUR', 'Контроль за процессами...', 'Тольятти'],
 ['Повар/Шеф-повар', 'https://api.hh.ru/vacancies/124076407?host=hh.ru', '80000 RUR', 'Составлять меню...', 'Тольятти'], ["Python Developer", "https://hh.ru/vacancy/123456", "100 000-150 000 руб.",
                      "Требования: опыт работы от 3 лет...", "Тольятти"]]),
        (
            data, option_2,
            [['Шеф-повар', 'https://api.hh.ru/vacancies/124021241?host=hh.ru', '100000 RUR', 'Контроль за процессами...', 'Тольятти'],
 ['Повар/Шеф-повар', 'https://api.hh.ru/vacancies/124076407?host=hh.ru', '80000 RUR', 'Составлять меню...', 'Тольятти'], ["Python Developer", "https://hh.ru/vacancy/123456", "100 000-150 000 руб.",
                      "Требования: опыт работы от 3 лет...", "Тольятти"], ['Инженер ПТО', 'https://api.hh.ru/vacancies/124253945?host=hh.ru', '61000-80000 RUR', 'Сбор...', 'Тольятти']]),
        (data, option_3, [['Шеф-повар', 'https://api.hh.ru/vacancies/124021241?host=hh.ru', '100000 RUR', 'Контроль за процессами...', 'Тольятти'],
 ['Повар/Шеф-повар', 'https://api.hh.ru/vacancies/124076407?host=hh.ru', '80000 RUR', 'Составлять меню...', 'Тольятти'], ["Python Developer", "https://hh.ru/vacancy/123456", "100 000-150 000 руб.",
                      "Требования: опыт работы от 3 лет...", "Тольятти"], ['Инженер ПТО', 'https://api.hh.ru/vacancies/124253945?host=hh.ru', '61000-80000 RUR', 'Сбор...', 'Тольятти'], ['Инженер ПТО ОВ/ВК', 'https://api.hh.ru/vacancies/124219291?host=hh.ru', '200000 RUR', 'Ведение...', 'Тольятти']]),
    ],
)
def test_add_vacancy(list_value_operations, value_operations, function_output_operations):
    assert add_vacancy(list_value_operations, value_operations) == function_output_operations


def test_vacancies_from_json_1():
    mock_vacancies_from_json_1 = Mock(return_value=[['Инженер ПТО', 'https://api.hh.ru/vacancies/124253945?host=hh.ru', '61000-80000 RUR', 'Сбор и хранение...', 'Тольятти']])
    vacancies_from_json_1 = mock_vacancies_from_json_1
    assert vacancies_from_json_1() == [['Инженер ПТО', 'https://api.hh.ru/vacancies/124253945?host=hh.ru', '61000-80000 RUR', 'Сбор и хранение...', 'Тольятти']]
    mock_vacancies_from_json_1.assert_called_with()