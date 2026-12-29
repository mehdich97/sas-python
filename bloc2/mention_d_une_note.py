note = float(input("entre une note:"))
if note < 0 or note > 20 :
    print(f"invalide")
elif note >= 16:
    print(f"Très bien")
elif note >= 14:
    print("bien")
elif note >= 12:
    print("Assez bien")
elif note >= 10 :
    print("Passable")
else :
    print("Non admis") 