def factorielle(n):
    f = 1
    for i in range (1 , n+1):
        f = f * i
    return f

print(factorielle(0))

def est_carre_parfait(n):
    for i in range (n+1):
        if i * i == n :
            return True         
   
   
    return False
        
           
    
    
print(est_carre_parfait(49))