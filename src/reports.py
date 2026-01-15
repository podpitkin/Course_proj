import datetime
from typing import Optional
import pandas as pd
from dateutil.relativedelta import relativedelta
import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.FileHandler("../logs/reports.log", encoding="utf-8"), logging.StreamHandler()],
)
logger = logging.getLogger(__name__)


def spending_by_category(data: pd.DataFrame, category: str, date: Optional[str] = None) -> pd.DataFrame:
    """Траты за последние 3 месяца от заданной даты."""
    logger.info("Начало выполнения spending_by_category. Категория: '%s', дата: %s", category, date or "текущая дата")

    df = pd.read_excel("../data/operations.xlsx", sheet_name="Отчет по операциям")
    df["Дата операции"] = pd.to_datetime(df["Дата операции"], dayfirst=False)
    if date is None:
        logger.debug("Загрузка данных из файла ../data/operations.xlsx")
        date = datetime.datetime.now()
    else:
        date = datetime.datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
    start_date = date - relativedelta(months=3)
    logger.debug("Период фильтрации: с %s по %s", start_date, date)
    logger.debug("Фильтрация по категории '%s'", category)
    filtered_df = df[
        (df["Дата операции"] >= start_date) & (df["Дата операции"] <= date) & (df["Категория"] == category)
    ]
    logger.info("Фильтрация завершена. Найдено %d записей", len(filtered_df))
    return filtered_df
