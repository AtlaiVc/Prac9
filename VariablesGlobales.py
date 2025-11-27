#Variables globales 

#Se crea una variable en el espacio global de nombres 

vg = 'Global' 

 

#Se crea una función que imprime la variable global 

def funcion_v1(): 
    print(vg) 

 

 

#Llamada a la función que imprime la variable global 

funcion_v1 () 

 

#Imprime la variable global 

print (vg) 

 

#Se crea una variable local que tiene el mismo nombre que la variable global 

def funcion_v2(): 
    vg = "Local" 
    print (vg) 

 

#Llamada a la función 

funcion_v2 () #Imprime valor local 

 

#Imprime la variable global 

print (vg) 

 

#Se trata de imprimir el valor de la variable global, a diferencia de la función_v1(), 

 # se creó en el espacio local de la funcion_v3() una variable con el mismo nombre, 

# por lo que se reemplaza la variable global 

 

def funcion_v3(): 
    print(vg) 
    vg = "Local" 
    print (vg) 

 

#Como se tiene una variable local y no se le ha asignado un valor, se genera un error 

funcion_v3() 

 

#Para resolver el problema anterior y especificar que se quiere hacer uso de la 

 # variable global dentro de la función funcion_v4(), se tiene que agregar la 

# palabra reservada global 

 

def funcion_v4 (): 
    global vg 
    print(vg) 
    vg = "Local" 
    print (vg) 

 

#Al momento de ejecutar la función se imprime el valor que tenía asignado vg 

 # antes de se modificado por la función. Después de asignar el valor, éste es impreso 

 

funcion_v4 () 

#Se imprime la variable global con su valor modificado 

print (vg) 
