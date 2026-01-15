import pandas as pd
from reports import spending_by_category
from views import main_views
from services import main_services

if __name__ == "__main__":
    view = main_views("2021-02-06 12:25:00")
    # print(view)

    service = main_services("../data/operations.xlsx", 2020, 2)
    # print(service)

    df = pd.read_excel("../data/operations.xlsx", sheet_name="Отчет по операциям")
    report = spending_by_category(df, "Дом и ремонт", "2021-12-29 22:32:24")
    # print(report)
