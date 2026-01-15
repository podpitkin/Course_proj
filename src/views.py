import json
import logging
from utils import (
    currency_rates,
    get_card_with_spend,
    get_data_time,
    get_path_and_period,
    get_time_for_greeting,
    get_top_transaction,
    stock_prices,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("../logs/main_views.log", encoding="utf-8"),  # запись в файл
        logging.StreamHandler(),  # вывод в консоль
    ],
)
logger = logging.getLogger(__name__)


def main_views(date_time):
    """Фильтр дат."""
    logger.info("Начало выполнения main_views с датой: %s", date_time)

    logger.debug("Вызов get_data_time(%s)", date_time)
    time_period = get_data_time(date_time)
    logger.debug("Получен период дат: %s", time_period)

    logger.debug("Вызов get_path_and_period с периодом %s", time_period)
    sorted_df = get_path_and_period("../data/operations.xlsx", time_period)
    logger.debug("Получен DataFrame с %d записями", len(sorted_df))

    """Приветствие."""
    logger.debug("Вызов get_time_for_greeting")
    greeting = get_time_for_greeting()
    logger.debug("Получено приветствие: %s", greeting)

    """фильтр по каждой карте."""
    logger.debug("Вызов get_card_with_spend")
    cards = get_card_with_spend(sorted_df)
    logger.debug("Получено %d карт", len(cards))

    """Топ-5 транзакций."""
    logger.debug("Вызов get_top_transaction (топ-5)")
    top_transactions = get_top_transaction(sorted_df, 5)
    logger.debug("Получено %d топ-транзакций", len(top_transactions))

    """Курс валют."""
    logger.debug("Вызов currency_rates")
    currency = currency_rates("../user_settings.json")
    logger.debug("Получено %d курсов валют", len(currency))

    """Стоимость акций из S&P500."""
    logger.debug("Вызов stock_prices")
    stock = stock_prices("../user_settings.json")
    logger.debug("Получено %d котировок акций", len(stock))

    data = {
        "greeting": greeting,
        "card": cards,
        "top_transactions": top_transactions,
        "currency_rates": currency,
        "stock_prices": stock,
    }
    logger.debug("Сформирован итоговый словарь с данными")

    json_data = json.dumps(data, ensure_ascii=False, indent=4)
    logger.info("Формирование JSON завершено. Длина: %d символов", len(json_data))
    return json_data
