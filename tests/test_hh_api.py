from unittest.mock import Mock


def test_load_vacancies():
    mock_load_vacancies = Mock(return_value="Получения вакансий")
    load_vacancies = mock_load_vacancies
    assert load_vacancies() == "Получения вакансий"
    mock_load_vacancies.assert_called_with()


def test_connect():
    mock_connect = Mock(return_value="Подключения к API")
    _connect = mock_connect
    assert _connect() == "Подключения к API"
    mock_connect.assert_called_with()







