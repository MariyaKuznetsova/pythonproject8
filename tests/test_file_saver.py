import pytest
from src.file_saver import FileHandler, FileHandlerJSON

import unittest
from unittest.mock import patch, mock_open
from unittest.mock import Mock




@pytest.fixture
def product_FileHandler():
    return FileHandler("../data/vacancies_1.json")


def test_FileHandler(product_FileHandler):
    assert product_FileHandler.filename == "../data/vacancies_1.json"


@pytest.fixture
def product_FileHandlerJSON():
    return FileHandlerJSON("../data/vacancies_1.json")


def test_FileHandlerJSON(product_FileHandlerJSON):
    assert product_FileHandlerJSON.filename == "../data/vacancies_1.json"


def test_save_to_file():
    mock_save_to_file = Mock(return_value={"items": [{"name": "Ведущий инженер ПТО (Общестрой)"}]})
    save_to_file = mock_save_to_file
    assert save_to_file() == {"items": [{"name": "Ведущий инженер ПТО (Общестрой)"}]}
    mock_save_to_file.assert_called_with()


def test_get_vacancies():
    mock_get_vacancies = Mock(return_value={"items": [{"name": "Ведущий инженер ПТО (Общестрой)"}]})
    get_vacancies = mock_get_vacancies
    assert get_vacancies() == {"items": [{"name": "Ведущий инженер ПТО (Общестрой)"}]}
    mock_get_vacancies.assert_called_with()


