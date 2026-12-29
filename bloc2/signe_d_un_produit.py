nombre1 = float(input("Premier nombre :"))
nombre2 = float(input("Deuxième nombre :"))
if nombre1 > 0 and nombre2 > 0 :
    print(f"positif")
elif nombre1 < 0 and nombre2 < 0 :
    print(f"positif")
elif nombre1 == 0 or nombre2 == 0 :
    print(f"null")
else:
    print(f"négatif")
