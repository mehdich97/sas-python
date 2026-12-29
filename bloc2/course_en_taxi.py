compteur = float(input("Prix au compteur:"))
heure = int(input("heure:"))
if compteur < 0 :
    print("erreur")
elif heure >= 0 and heure <=23 :
    if heure >= 20 or heure < 6 :
        apayer= compteur*1.5
        print(f"A payer:{apayer:.2f}")
    elif heure >=6 or heure <20:
        print(f"A payer:{compteur:.2f}")
    
else :
    print("erreur")

   
    


    