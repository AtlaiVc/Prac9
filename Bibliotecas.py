#Bibliotecas 

#Para utilizar una biblioteca, ésta se debe de importar 
import math 

x = math.cos (math.pi) 

print (x) 

#También se pueden importar todas las funciones de la bibliotecas, de esta manera no se tiene que usar el  

#de la biblioteca, que en el ejemplo anterior fue math 

from math import* 

x = cos (pi) 

# No se utiliza el prefijo math 

print (x) 

#Otra manera es importar sólo las funciones que se necesitan 
from math import cos, pi 

x = cos (pi) 

print (x) 

#Una vez que la biblioteca está importada, se pueden conocer las funciones que éste contiene 

#Una vez que la biblioteca está importada, se pueden conocer las funciones que éste contiene 

print (dir (math) ) 

#Para conocer cómo utilizar las funciones, se puede utilizar la función help 

help (math.log) 

#Se puede definir un alias para llamar a las funciones que tiene la biblioteca math. 

#Esta es la forma más recomendada para importar módulos, ya que de esta manera se sabe de qué módulo  

import math as ma 

x = ma.cos (ma.pi) 

print (x) 


 

 