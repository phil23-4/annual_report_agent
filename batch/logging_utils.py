import csv
from pathlib import Path

from config.settings import LOG_PATH


def init_log(path: str | Path = LOG_PATH):
    """
    Initialize the batch log CSV with headers.
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["company", "ticker", "status", "output", "error"],
        )
        writer.writeheader()


def append_log(row: dict, path: str | Path = LOG_PATH):
    """
    Append a single result row to the batch log CSV.
    """
    p = Path(path)
    with p.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["company", "ticker", "status", "output", "error"],
        )
        writer.writerow(row)
