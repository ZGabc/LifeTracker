
import pandas as pd

def load_data():
    return pd.read_csv("data.csv")

def show_stats():
    df = load_data()

    print("\n=== Statystyki ===")
    for col in ["sleep","study","work","sport","social","reading"]:
        print(f"{col}: średnia {df[col].mean():.2f} h | suma {df[col].sum():.2f} h")

def life_projection():
    df = load_data()

    print("\n=== Prognoza do 80 roku życia ===")

    for col in ["sleep","study","work","sport","social","reading"]:
        avg = df[col].mean()
        years = avg * 365 * 80 / 24 / 365
        print(f"{col}: {years:.1f} lat")

def productivity_ranking():
    df = load_data()

    df["score"] = (
        df["study"]
        + df["sport"]
        + df["reading"]
        - 0.5 * df["social"]
    )

    best = df.loc[df["score"].idxmax()]

    print("\n=== Najbardziej produktywny dzień ===")
    print(best["date"])
    print(f"Wynik: {best['score']:.2f}")
