
import pandas as pd
from datetime import date
from pathlib import Path

CSV_FILE = "data.csv"

def add_entry():
    print("\n=== Dodaj wpis ===")
    today = input(f"Data [domyślnie {date.today()}]: ").strip() or str(date.today())

    data = {
        "date": today,
        "sleep": float(input("Sen (h): ")),
        "study": float(input("Nauka (h): ")),
        "work": float(input("Praca (h): ")),
        "sport": float(input("Sport (h): ")),
        "social": float(input("Social media (h): ")),
        "reading": float(input("Czytanie (h): "))
    }

    df = pd.DataFrame([data])

    if Path(CSV_FILE).exists():
        df.to_csv(CSV_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(CSV_FILE, index=False)

    print("Zapisano wpis.")
