import json
import os
from datetime import datetime
import pandas as pd
import requests
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv("API_KEY")
api_key_2 = os.getenv("API_KEY_2")
url = "https://api.apilayer.com/currency_data/convert"


def get_time_for_greeting():
    """Приветствие «Доброе утро» / «Добрый день» / «Добрый вечер» / «Доброй ночи» в зависимости от текущего времени."""
    date = datetime.now()
    user_hour = date.hour
    if user_hour >= 6 and user_hour < 12:
        return "Доброе утро"
    elif user_hour >= 12 and user_hour < 18:
        return "Добрый день"
    elif user_hour >= 18 and user_hour < 23:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


def get_data_time(date_time, date_format: str = "%Y-%m-%d %H:%M:%S"):
    """Получение периода дат"""
    dt = datetime.strptime(date_time, date_format)
    start_of_month = dt.replace(day=1)

    return [
        start_of_month.strftime("%d.%m.%Y %H:%M:%S"),
        dt.strftime("%d.%m.%Y %H:%M:%S"),
    ]


def get_path_and_period(path_to_file, period_date):
    """Сортировка дат."""
    df = pd.read_excel(path_to_file, sheet_name="Отчет по операциям")
    df["Дата операции"] = pd.to_datetime(df["Дата операции"], dayfirst=True)

    start_date = datetime.strptime(period_date[0], "%d.%m.%Y %H:%M:%S")
    end_date = datetime.strptime(period_date[1], "%d.%m.%Y %H:%M:%S")

    filtered_df = df[(df["Дата операции"] >= start_date) & (df["Дата операции"] <= end_date)]

    sorted_df = filtered_df.sort_values(by="Дата операции", ascending=True)
    return sorted_df


def get_card_with_spend(sorted_df):
    """Получение информации по карте (последние 4 цифры карты, сумма расходов, кэшбэк)"""
    card_spend_transaction = []
    card_sorted = sorted_df[["Номер карты", "Сумма операции", "Кэшбэк", "Сумма операции с округлением"]]

    for index, row in card_sorted.iterrows():
        if row["Сумма операции"] < 0:
            last_digist = str(row["Номер карты"]).replace("*", "")
            total_spend = row["Сумма операции с округлением"]
            cashback = total_spend // 100
            row = {
                "last_digist": last_digist,
                "total_spend": total_spend,
                "cashback": cashback,
            }
            card_spend_transaction.append(row)
    return card_spend_transaction


def get_top_transaction(sorted_df, get_top):
    """5 топ транзакций"""
    get_transactions = []
    sorted_transactions = sorted_df.sort_values(by="Сумма операции", ascending=True)
    top_transact_sort = sorted_transactions.head(get_top)

    for index, row in top_transact_sort.iterrows():
        row = {
            "date": row["Дата платежа"],
            "amount": row["Сумма операции"],
            "category": row["Категория"],
            "description": row["Описание"],
        }
        get_transactions.append(row)
    return get_transactions


def currency_rates(path):
    """Курс валют"""
    currency_result = []
    with open(path, "r") as file:
        data = json.load(file)
        curency = data["user_currencies"]

        for curens in curency:
            payload = {"amount": 1, "from": f"{curens}", "to": "RUB"}
            headers = {"apikey": api_key}
            response = requests.request("GET", url, headers=headers, params=payload)

            if response.status_code == 200:
                result = response.json()
                cur_rates = {
                    "currency": result["query"]["from"],
                    "rate": round(result["result"], 2),
                }

                currency_result.append(cur_rates)

        return currency_result


def stock_prices(path):
    """Стоимость акций из S&P500"""
    stock_result = []
    with open(path, "r") as file:
        data = json.load(file)
        stocks = data["user_stocks"]
        for stock in stocks:
            response = requests.get(
                f"https://financialmodelingprep.com/stable/profile?symbol={stock}&apikey={api_key_2}"
            )
            stock_price = {
                "symbol": response.json()[0]["symbol"],
                "price": response.json()[0]["price"],
            }
            stock_result.append(stock_price)
        return stock_result
