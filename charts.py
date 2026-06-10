
import os
import pandas as pd
import matplotlib.pyplot as plt

def generate_charts():
    os.makedirs("charts", exist_ok=True)

    df = pd.read_csv("data.csv")

    plt.figure(figsize=(8,4))
    plt.plot(df["date"], df["sleep"])
    plt.title("Sen w czasie")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/sleep.png")
    plt.close()

    totals = df[["study","work","sport","social","reading"]].sum()

    plt.figure(figsize=(6,6))
    plt.pie(totals, labels=totals.index, autopct="%1.1f%%")
    plt.title("Rozkład aktywności")
    plt.savefig("charts/activity_pie.png")
    plt.close()

    print("Wykresy zapisane w folderze charts.")
