def prix_course(compteur, heure) :
    if compteur < 0 :
      return"erreur"
    elif heure >= 0 and heure <=23 :
      if heure >= 20 or heure < 6 :
        apayer= compteur*1.5
        return apayer
      elif heure >=6 or heure <20:
        return compteur
    
    else :
      return"erreur "

assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5)  == 15.0 
print("tout va bien") 


print(prix_course(10, 19))    