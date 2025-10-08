# Durchschnittliche Filmwertung berechnen.
ratings = []
count = int(input("Geben Sie die Anzahl der Nutzer ein: "))
for i in range(count):
    r = int(input(f"Geben Sie Bewertung #{i+1} ein (1-5): "))
    ratings.append(r)
avg = sum(ratings) / count if count else 0
print(ratings)
print("Der Durchschnitt ist:", avg)

# Erklärung (DE): Wir sammeln Eingaben in einer Liste, sum() / Anzahl liefert Mittelwert
