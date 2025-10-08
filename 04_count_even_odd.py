# Anzahl gerader und ungerader Zahlen in einer 2D-Liste zählen.
nums = [[1, 2, 3], [4, 5, 6]]
even = 0
odd = 0
for row in nums:
    for n in row:
        if n % 2 == 0:
            even += 1
        else:
            odd += 1
print("even:", even)
print("odd:", odd)

# Erklärung (DE): Modulo 2 entscheidet über gerade/ungerade, Zähler erhöhen