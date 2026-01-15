import pytest
from unittest.mock import patch
from datetime import datetime
from src.utils import get_time_for_greeting, get_card_with_spend, get_top_transaction, get_data_time
import pandas as pd


def test_get_card_with_spend():
    test_data = pd.DataFrame({
        "Номер карты": ["1234****5678", "9876****4321", "1111****2222"],
        "Сумма операции": [-1500, -2500, 1000],
        "Кэшбэк": [15, 25, 10],
        "Сумма операции с округлением": [1500, 2500, 3000]
    })

    result = get_card_with_spend(test_data)

    expected = [
        {
            "last_digist": "12345678",
            "total_spend": 1500,
            "cashback": 15
        },
        {
            "last_digist": "98764321",
            "total_spend": 2500,
            "cashback": 25
        }
    ]

    assert result == expected
    assert len(result) == 2

def test_get_top_transaction():
    test_data = pd.DataFrame({
        "Дата платежа": [
            "2023-01-15",
            "2023-02-20",
            "2023-03-10",
            "2023-04-05",
            "2023-05-12",
            "2023-06-18"
        ],
        "Сумма операции": [-5000, -2000, -8000, -1500, -3000, -1000],
        "Категория": ["Продукты", "Транспорт", "Развлечения", "Кафе", "Одежда", "Подарки"],
        "Описание": [
            "Покупка в супермаркете",
            "Проездной",
            "Кинотеатр",
            "Кофе с другом",
            "Новый свитер",
            "Подарок другу"
        ]
    })

    result = get_top_transaction(test_data, 5)

    expected = [
        {"date": "2023-03-10", "amount": -8000, "category": "Развлечения", "description": "Кинотеатр"},
        {"date": "2023-01-15", "amount": -5000, "category": "Продукты", "description": "Покупка в супермаркете"},
        {"date": "2023-05-12", "amount": -3000, "category": "Одежда", "description": "Новый свитер"},
        {"date": "2023-02-20", "amount": -2000, "category": "Транспорт", "description": "Проездной"},
        {"date": "2023-04-05", "amount": -1500, "category": "Кафе", "description": "Кофе с другом"}
    ]

    assert result == expected
    assert len(result) == 5