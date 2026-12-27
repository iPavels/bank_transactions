from pathlib import Path

import pandas as pd


def load_transactions(file_path: str | Path) -> pd.DataFrame:
    """Загружает транзакции из Excel-файла."""
    transactions = pd.read_excel(file_path)

    transactions["Дата операции"] = pd.to_datetime(
        transactions["Дата операции"],
        format="%d.%m.%Y %H:%M:%S",
        errors="coerce",
    )

    transactions["Дата платежа"] = pd.to_datetime(
        transactions["Дата платежа"],
        format="%d.%m.%Y",
        errors="coerce",
    )

    return transactions
