def lire_nombre(invite):
    while True:
        saisie = input(invite).strip().replace(",", ".")
        try:
            return float(saisie)
        except ValueError:
            print("Saisie invalide, merci d'entrer un nombre.")


print("1. Celsius → Fahrenheit et Kelvin")
print("2. Fahrenheit → Celsius et Kelvin")
choix = input("Votre choix (1 ou 2) : ").strip()

if choix == "1":
    c = lire_nombre("Température en °C : ")
    if c < -273.15:
        print("Impossible : en dessous du zéro absolu.")
    else:
        f = c * 9 / 5 + 32
        k = c + 273.15
        print(f"{c}°C = {f:.2f}°F = {k:.2f}K")
elif choix == "2":
    f = lire_nombre("Température en °F : ")
    c = (f - 32) * 5 / 9
    if c < -273.15:
        print("Impossible : en dessous du zéro absolu.")
    else:
        k = c + 273.15
        print(f"{f}°F = {c:.2f}°C = {k:.2f}K")
else:
    print("Choix invalide : tapez 1 ou 2.")