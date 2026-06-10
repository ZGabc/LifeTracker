
from tracker import add_entry
from analytics import show_stats, life_projection, productivity_ranking
from charts import generate_charts

while True:
    print("""
==== LifeTracker ====
1. Dodaj wpis
2. Statystyki
3. Wygeneruj wykresy
4. Prognoza życia
5. Ranking produktywności
6. Wyjście
""")

    choice = input("Wybierz opcję: ")

    if choice == "1":
        add_entry()
    elif choice == "2":
        show_stats()
    elif choice == "3":
        generate_charts()
    elif choice == "4":
        life_projection()
    elif choice == "5":
        productivity_ranking()
    elif choice == "6":
        break
    else:
        print("Nieprawidłowa opcja.")
