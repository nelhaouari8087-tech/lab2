original = input("Un mot ou une phrase : ")

print(f"Longueur   : {len(original)}")
print(f"Majuscules : {original.upper()}")
print(f"Minuscules : {original.lower()}")
print(f"Inversé    : {original[::-1]}")

print(f"Original inchangé : {original}")

nettoye = "".join(c.lower() for c in original if c.isalnum())
if nettoye and nettoye == nettoye[::-1]:
    print("C'est un palindrome.")
else:
    print("Ce n'est pas un palindrome.")