"""Загрузка суточных наблюдений в Сиэтле."""
import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data(path=ROOT / "data/source.csv"):
    rows = []
    with path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            row["date"] = date.fromisoformat(row["date"])
            for field in ("temp_max", "temp_min", "wind", "precipitation"):
                row[field] = float(row[field])
            rows.append(row)
    return sorted(rows, key=lambda row: row["date"])
