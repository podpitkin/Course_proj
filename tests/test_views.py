import pytest
import pandas as pd
from unittest.mock import patch
import json
from src.views import main_views


MOCK_TIME_PERIOD = ("2023-01-01", "2023-12-31")
MOCK_SORTED_DF = pd.DataFrame({
    "Карта": ["Visa", "MasterCard"],
    "Сумма": [1000, 2000]
})
MOCK_GREETING = "Добрый день!"
MOCK_CARDS = {"Visa": 1000, "MasterCard": 2000}
MOCK_TOP_TRANSACTIONS = [{"id": 1, "sum": 500}, {"id": 2, "sum": 300}]
MOCK_CURRENCY = {"USD": 90.5, "EUR": 100.2}
MOCK_STOCK = {"AAPL": 175.3, "MSFT": 400.1}


@patch("utils.get_data_time")
@patch("utils.get_path_and_period")
@patch("utils.get_time_for_greeting")
@patch("utils.get_card_with_spend")
@patch("utils.get_top_transaction")
@patch("utils.currency_rates")
@patch("utils.stock_prices")
def test_main_views_success(
    mock_get_data_time,
    mock_get_path_and_period,
    mock_get_time_for_greeting,
    mock_get_card_with_spend,
    mock_get_top_transaction,
    mock_currency_rates,
    mock_stock_prices
):
    """Тест: успешный вызов main_views, все зависимости замоканы."""

    mock_get_data_time.return_value = MOCK_TIME_PERIOD
    mock_get_path_and_period.return_value = MOCK_SORTED_DF
    mock_get_time_for_greeting.return_value = MOCK_GREETING
    mock_get_card_with_spend.return_value = MOCK_CARDS
    mock_get_top_transaction.return_value = MOCK_TOP_TRANSACTIONS
    mock_currency_rates.return_value = MOCK_CURRENCY
    mock_stock_prices.return_value = MOCK_STOCK

    # Вызываем функцию
    result = main_views("2023-06-15 10:00:00")

    # Парсим JSON
    parsed = json.loads(result)

    # Проверяем результат
    assert parsed["greeting"] == MOCK_GREETING
    assert parsed["card"] == MOCK_CARDS
    assert parsed["top_transactions"] == MOCK_TOP_TRANSACTIONS
    assert parsed["currency_rates"] == MOCK_CURRENCY
    assert parsed["stock_prices"] == MOCK_STOCK