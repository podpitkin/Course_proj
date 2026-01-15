import pandas as pd
import json
import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("../logs/main_services.log", encoding="utf-8"),  # лог в файл
        logging.StreamHandler()  # вывод в консоль
    ]
)
logger = logging.getLogger(__name__)


def main_services(data, year, month):
    """
    Анализирует данные из Excel, фильтрует по году/месяцу и кэшбэку,
    группирует по категориям и возвращает JSON с суммами (в сотнях).
    """
    logger.info("Начало выполнения main_services. Год: %d, Месяц: %d, Данные: %s",
                year, month, data)

    try:
        if isinstance(data, str):
            logger.debug("Загрузка данных из файла: %s", data)
            df = pd.read_excel(data)
        else:
            logger.debug("Использование переданного DataFrame (shape: %s)", data.shape)
            df = data.copy()

        logger.debug("Преобразование столбца 'Дата операции' в datetime")
        df["Дата операции"] = pd.to_datetime(
            df["Дата операции"],
            format='%d.%m.%Y %H:%M:%S',
            errors='coerce'
        )

        valid_dates = df["Дата операции"].notna().sum()
        logger.debug("Корректных дат после преобразования: %d из %d",
                     valid_dates, len(df))

        logger.debug("Фильтрация по году=%d и месяцу=%d", year, month)
        filter_df = df[
            (df['Дата операции'].dt.year == year) &
            (df['Дата операции'].dt.month == month)
            ]
        logger.debug("После фильтрации по дате: %d записей", len(filter_df))

        logger.debug("Фильтрация по 'Кэшбэк' > 0")
        filter_df = filter_df[filter_df['Кэшбэк'] > 0]
        logger.debug("После фильтрации по кэшбэку: %d записей", len(filter_df))

        logger.debug("Группировка по 'Категория' и суммирование 'Сумма операции с округлением'")
        sort_data = filter_df.groupby('Категория')['Сумма операции с округлением'].sum()
        sort_data = sort_data // 100
        logger.debug("Получено %d категорий после группировки", len(sort_data))

        result = sort_data.to_dict()
        logger.debug("Результат в виде словаря: %s", result)

        json_result = json.dumps(result, ensure_ascii=False, indent=4)
        logger.info("Формирование JSON завершено. Длина: %d символов", len(json_result))

        return json_result

    except Exception as e:
        logger.error("Ошибка в main_services: %s", str(e), exc_info=True)
        raise
