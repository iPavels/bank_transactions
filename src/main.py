from pathlib import Path

from src.utils import load_transactions


def main():
    file_path = Path(__file__).resolve().parent.parent / "data" / "operations.xls"

    transactions = load_transactions(file_path)

    print("=== ИНФОРМАЦИЯ О ТРАНЗАКЦИЯХ ===")
    print(f"Всего операций: {len(transactions)}")

    print("\n=== ПЕРИОД ===")
    print(f"От: {transactions['Дата операции'].min()}")
    print(f"До: {transactions['Дата операции'].max()}")

    print("\n=== УСПЕШНЫЕ ОПЕРАЦИИ ===")
    successful = transactions[transactions["Статус"] == "OK"]
    print(f"Количество: {len(successful)}")

    print("\n=== НЕУСПЕШНЫЕ ОПЕРАЦИИ ===")
    failed = transactions[transactions["Статус"] == "FAILED"]
    print(f"Количество: {len(failed)}")


if __name__ == "__main__":
    main()