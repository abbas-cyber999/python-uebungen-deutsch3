# Summe aller Elemente in einer 2D-Liste berechnen.
matrix = [[1, 2, 3], [4, 5, 6]]
total = 0
for row in matrix:
    for x in row:
        total += x
print(total)  # 21

# Erklärung (DE): Wir iterieren über Zeilen und Elemente und addieren zur Summe
