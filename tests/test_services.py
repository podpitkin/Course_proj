import pytest
from src.services import main_services
import json
import pandas as pd
from unittest.mock import patch



EMPTY_DF = pd.DataFrame(columns=[
    "Дата операции", "Кэшбэк", "Сумма операции с округлением", "Категория"
])

NO_CASHBACK_DF = pd.DataFrame({
    "Дата операции": ["05.10.2023 10:00:00"],
    "Кэшбэк": [0],
    "Сумма операции с округлением": [10000],
    "Категория": ["Еда"]
})


def test_main_services_file_not_found(invalid_file_path):
    """Тест: файл не найден."""
    with pytest.raises(FileNotFoundError):
        main_services(invalid_file_path, 2023, 10)


@patch("pandas.read_excel")
def test_all_zero_cashback(mock_read_excel):
    """Все операции с кэшбэком = 0."""
    mock_read_excel.return_value = NO_CASHBACK_DF

    result = main_services("dummy_path.xlsx", 2023, 10)
    parsed = json.loads(result)


@patch("pandas.read_excel")
def test_empty_dataframe(mock_read_excel):
    """Пустой DataFrame из Excel."""
    mock_read_excel.return_value = EMPTY_DF

    result = main_services("dummy_path.xlsx", 2023, 10)
    parsed = json.loads(result)

    assert parsed == {}