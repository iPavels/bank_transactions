
import pandas as pd

from src.utils import load_transactions


def test_load_transactions(tmp_path):
    """Проверяем загрузку транзакций из Excel."""

    data = {
        "Дата операции": ["31.12.2021 16:44:00"],
        "Дата платежа": ["31.12.2021"],
        "Сумма операции": [-160.89],
        "Статус": ["OK"],
    }

    dataframe = pd.DataFrame(data)

    file_path = tmp_path / "test.xlsx"
    dataframe.to_excel(file_path, index=False)

    result = load_transactions(file_path)

    assert len(result) == 1
    assert isinstance(result["Дата операции"].iloc[0], pd.Timestamp)
    assert result["Сумма операции"].iloc[0] == -160.89
    assert result["Статус"].iloc[0] == "OK"
