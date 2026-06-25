import csv
from pathlib import Path


def load_companies(csv_path: str | Path):
    """
    Yield dicts with 'company' and 'ticker' from a CSV file.
    CSV must contain at least a 'company' column; 'ticker' is optional.
    """
    p = Path(csv_path)
    if not p.exists():
        raise FileNotFoundError(f"Company CSV not found: {p}")

    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if "company" not in reader.fieldnames:
            raise ValueError("CSV must contain a 'company' column.")
        for row in reader:
            yield {
                "company": row["company"].strip(),
                "ticker": (row.get("ticker") or "").strip(),
            }
