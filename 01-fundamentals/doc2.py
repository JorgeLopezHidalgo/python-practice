"""#Solicitar datos a un usuario
nombre= input("hola, introduce tu nombre: ")#Guarda lo que el usuario te pide
print(type(nombre))

#Casteo de entrada de usuario
# -> int()
# ->float()
# ->double()
edad= int(input("Por favor ingresa tu edad: "))
print(type(edad))

#Definicion de una funcion
def hola():
	print("Hola, te saludo desde Python")
	print("Que gusto que estes aqui.")
#FOR x 5 veces
for i in range(15):
	hola()

"""
"""
#Programa de saludo personalizado

def saludo_pers(name, age, number):
	print("hola" +  name  + "tienes" , age)#No se le pone concatenacion a "age" porque es numero y lo intenta sumar
	print("tu numero de cuenta es: ", number)



nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
numero_cuenta= int(input("Ingresa tu numero de cuenta: "))

saludo_pers(nombre, edad, numero_cuenta)
"""

"""
variable1 = "Jorge"
variable2 = str(5)
variable3= variable1 + variable2
print(variable3)
"""
#global b
"""b = 4#UNA VARIABLE GLOBAL. Pertenece al ambito del programa principal

#Las variables dentro de las funciones no pueden salir, no se les puede acceder desde fuera
def fun():
	a=7 #Enclosed Scope
	print(a)#variable local


fun()
print(a)#No se puede sacar ya que le pertenece a la funcion, no se puede leer de dentro a fuera
"""

#Ejercicio: Duplicar numero
"""
def duplicar(number):
	number_dup = number *2
	return number_dup

#Llamado de funcion
resultado = duplicar(10)
print("El resultado es:  ", resultado)
"""
"""
def duplicar(number):
	number_dup = number *2
	return number_dup

#for i in range (5):

bandera = True
continuar = "si"
while bandera == True:
	#BANDERA: variable con un valor booleano
	numero= int(input("dame un valor para duplicar "))
	resultado= duplicar(numero)
	print("El resultado es: ", resultado)
	continuar=(input("Quieres continuar?"))
	if continuar == "si":
		numero = int(input("dame un valor para continuar"))
		resultado= duplicar(numero)
		print("El resultado es: ", resultado)
		bandera = True
	else:
		bandera = False


def contador(max):
	n=0
	while n < max:
			yield n
			n=n+1

mycount = contador(5)

for i in mycount:
	print(i)
	print(type(i))

"""



 
























