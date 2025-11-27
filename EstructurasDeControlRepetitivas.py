#Estructuras de control repetitivas 

#Ciclo while 

 

#EJemp1o 1 

def cuenta (limite): 
    i= limite 
    while True: 
        print (i) 
        i = i -1 
        if i == 0: 
            break # Rompiendo el ciclo 

cuenta (10) 

 

 

#Ejemplo 2 

 

def factorial (n) : 
    i = 2 
    tmp = 1 
    while i <n+1: 
        tmp = tmp * i 
        i = i + 1 
    return tmp 

 

print (factorial (4)) 

 

print (factorial(6)) 

 

 

#Ciclo for 

for x in [1,2,3,4,5]: 
    print (x) 

 

#La función range() sirve para generar una lista 

 

for x in range (5): #este caso es equivalente a range (0,5) 
    print (x) 

 

#También se puede inizializar desde números negativos 

for x in range (-5,2) : 
    print (x) 

 

for num in ["uno", "dos", "tres","cuatro"]: 
    print (num) 

 