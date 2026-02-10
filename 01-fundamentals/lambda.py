#Lambda es una funcion pequeña y anonima que puede tener muchos argumentos para solo una expresión 
#Sintaxis lamda argumentos: expresion 

#x = lambda a: a + 10
#print(x(5))  # Output: 15

#FUNCIONES LAMBDA
#SON FUNCIONES ANONIMAS 

#Apartado 1: Deinir una funcion Lambda

suma = lambda a, b: a + b
print(suma(3, 5))  # Output: 8
print(suma(10, 20))  # Output: 30

saludar= lambda nombre: print(f"hola {nombre}!!!!")
saludar("Juan")  # Output: Hola Juan!!!!
""" Apartado 2: llamar funciones dentro de una lambda 
Dentro de la expresion de una funcion lambda podemos llamar a otras funciones definidas previamente"""
maximo = lambda a,b,c: f"El numero mayor entre {a}, {b} y {c} es {max(a,b,c)}"
print(maximo(5,10,3))  # Output: El numero mayor entre 5, 10 y 3 es 10


#Apartado 3: Funciones lambda dentro de funciones 
""" Podemos definir funciones lambda dentreo de funciones convencionales.
Esto nos perminte generar funciones lambda con distintos parametros de entrada segun la necesidad"""

def poner_prefijo(prefijo):
    return lambda nombre: f"{prefijo} {nombre}"

addMr= poner_prefijo("Mr")
addSr= poner_prefijo("Sr")
addMiss = poner_prefijo("Miss")

print(addMr("Juan"))
print(addSr("Julian"))
print(addMiss("Julia"))
def elevarA(exponente):
    return lambda base: base**exponente

elevarCuadrado = elevarA(2)
elevarCubo = elevarA(3)



