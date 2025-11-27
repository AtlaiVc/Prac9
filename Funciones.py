#Funciones 

#Las funciones pueden recibir n número de parámetros, no se necesita indicar el tipo  

def imprime_nombre(nombre): 
    print ("hola "+nombre) #Las cadenas se pueden concatenar con el + 

 

#Llamada a la función  

imprime_nombre("JJ" ) 

 

#Definiendo una función que regresa el cuadrado de un número 

def cuadrado(x): 

    return x**2 

 

x=5 

#La función format() sirve para convertir los parámetros que recibe, en cadenas; 

 

print("El cuadrado de {} es {}".format(x, cuadrado(x))) #La función cuadrado() regresa un valo 

 

 

#Definiendo una función que regrese más de un valor  

def varios (x): 

    return x**2, x**3, x**4 

 

#Los valores que regresa la función pueden ser guardado en variables separadas por , 

val1 , val2, val3 = varios(2) 

print("{} {} {}". format(val1, val2, val3)) 

 

 

#Función con un parámetro con un valor por defecto 

def cuadrado_default (x=3): 

    return x**2 

 

#Como la función tiene un valor por defailt, si se manda llamar la función sin especificar el pe 

#tiene por defecto  

cuadrado_default() 

 

#La función regresa tres, valores, pero sólo nos interesa el primero y el tercero 

val4,_,val5 = varios (2) 

print("{} {}".format(val4, val5)) 