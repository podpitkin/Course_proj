import pytest
import pandas as pd
from src.reports import spending_by_category
from unittest.mock import patch
from datetime import datetime


TEST_DATA = pd.DataFrame({
    "Дата операции": [
        "2023-01-15 10:00:00",
        "2023-02-20 11:00:00",
        "2023-04-10 12:00:00",  # попадает в интервал (от 2023-04-01)
        "2023-05-05 13:00:00",  # граница (если дата = 2023-05-05)
        "2023-06-10 14:00:00"   # вне интервала
    ],
    "Категория": ["Продукты", "Продукты", "Продукты", "Продукты", "Продукты"],
    "Сумма": [1000, 2000, 1500, 3000, 4000]
})



@patch("pandas.read_excel")
def test_single_record_in_period(mock_read_excel):
    """Тест: одна запись попадает в период."""
    single_record = pd.DataFrame({
        "Дата операции": ["2023-03-15 10:00:00"],
        "Категория": ["Продукты"],
        "Сумма": [2500]
    })
    mock_read_excel.return_value = single_record

    result = spending_by_category(
        data=single_record,
        category="Продукты",
        date="2023-05-05 00:00:00"
    )

    assert len(result) == 1
    assert result.iloc[0]["Сумма"] == 2500

@patch("pandas.read_excel")
def test_no_data_in_period(mock_read_excel):
    """Тест: нет данных за указанный период."""
    mock_read_excel.return_value = TEST_DATA

    result = spending_by_category(
        data=TEST_DATA,
        category="Продукты",
        date="2023-01-01 00:00:00"  # период: 2022-10-01 — 2023-01-01
    )

    assert len(result) == 0