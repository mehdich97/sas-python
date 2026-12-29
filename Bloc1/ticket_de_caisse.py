article = input("Article:")
prix = float(input("Prix :"))
quantite = int(input("Quantite:"))
remise = float(input("Remise en %:"))
print(f"{quantite}x{article}")
total = prix * quantite
R = total * remise/100
payer = total - R 
print(f"total:{total:.2f}DH")
print (f"Remise:{R:.2f}DH")
print(f"A payer:{payer:.2f}DH")