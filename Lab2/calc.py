def lire_nombre(invite):
    while True:
        saisie = input(invite).strip().replace(",", ".")
        try:
            return float(saisie)
        except ValueError:
            print("Saisie invalide, merci d'entrer un nombre (ex. 4.5).")


a = lire_nombre("Premier nombre : ")
b = lire_nombre("Second nombre : ")

print("Opérations disponibles : +  -  *  /")
op = input("Opérateur : ").strip()

resultat = None

if op == "+":
    resultat = a + b
elif op == "-":
    resultat = a - b
elif op == "*":
    resultat = a * b
elif op == "/":
    if b == 0:
        print("Erreur : division par zéro impossible.")
    else:
        resultat = a / b
else:
    print(f"Erreur : opérateur « {op} » invalide.")

if resultat is not None:
    print(f"{a} {op} {b} = {resultat}")