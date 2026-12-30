nm = 37
essai = 0
while True :
    n =int(input("Ton nombre :"))
    essai += 1
    if n == nm :
        print(f"Bravo, trouvé en {essai} essais")
        break
    elif n > nm :
        print("trop grand")
    else :
        print("trop petit")
    