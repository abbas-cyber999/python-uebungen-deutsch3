# Wöchentliche Temperaturen: Liste, Maximum und Minimum.
temps = []
for i in range(7):
    t = float(input(f"Temperatur für Tag {i+1} eingeben: "))
    temps.append(t)
print(temps)
print("Maximum:", max(temps))
print("Minimum:", min(temps))

# Erklärung (DE): Eingaben -> Liste; max() und min() liefern Extremwerte.
