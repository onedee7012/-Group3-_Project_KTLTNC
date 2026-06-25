import csv
from pathlib import Path

class HistoryManager:
    BASE_DIR = Path(__file__).resolve().parent
    FILE_NAME = BASE_DIR / "history.txt"
    CSV_NAME = BASE_DIR / "history.csv"

    @staticmethod
    def save(expression, result, x_value=""):
        with open(HistoryManager.FILE_NAME, "a", encoding="utf-8") as file:
            file.write(f"{expression} | {x_value} | {result}\n")

    @staticmethod
    def load():
        try:
            with open(HistoryManager.FILE_NAME, "r", encoding="utf-8") as file:
                return file.readlines()
        except FileNotFoundError:
            return []

    @staticmethod
    def clear():
        with open(HistoryManager.FILE_NAME, "w", encoding="utf-8"):
            pass

    @staticmethod
    def export_csv():
        lines = HistoryManager.load()
        with open(HistoryManager.CSV_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Expression", "x", "Result"])
            for line in lines:
                parts = line.strip().split("|")
                if len(parts) == 3:
                    writer.writerow([
                        parts[0].strip(),
                        parts[1].strip(),
                        parts[2].strip()
                    ])
        return HistoryManager.CSV_NAME