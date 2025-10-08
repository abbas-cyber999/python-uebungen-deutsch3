# Einfaches Bestandsmanagement mit zwei parallelen Listen.
items = []
qtys = []
n = int(input("Anzahl der Produkte: "))
for i in range(n):
    name = input(f"Produktname #{i+1}: ").strip()
    q = int(input("Menge: "))
    items.append(name)
    qtys.append(q)

print(tuple(items))
print(tuple(qtys))
for i in range(len(items)):
    print(f"{items[i]} ---> {qtys[i]}")

# Erklärung (DE): Zwei Listen halten Namen und Mengen; gleicher Index verknüpft die Daten
