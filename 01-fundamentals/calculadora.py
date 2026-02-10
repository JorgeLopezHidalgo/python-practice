"""
Programar una calculadora que realice las operaciones básicas incluyendo la operacion 
"módulo". Agregar una rutina que le pregunte varias veces al usuario si quiere
realizar mas operaciones.

"""
numero_1 = 1

print("El siguiente programa se encarga de realizar operaciones")
print("¿Que operacion desea hacer?")
cadena = """1)SUMA
2)RESTA
3)MULTIPLICACION
4)DIVISI0ON
5)EXPONENTE
6)MODULO
"""
print(cadena)

x = int(input("Usted ha elegido "))



if x == 1:
	num1 = int(input("Introduzca el primer digito "))
	num2 = int(input("Introduzca el segundo digito "))		
	print("El resultado de tu operacion es ", num1+num2)


elif x == 2:
	num1 = int(input("Introduzca el primer digito "))
	num2 = int(input("Introduzca el segundo digito "))
	print("El resultado de tu operacion es ", num1-num2)

elif x == 3:
	num1 = int(input("Introduzca el primer digito "))
	num2 = int(input("Introduzca el segundo digito "))
	print("El resultado de tu operacion es ", num1*num2)

elif x == 4: 
	num1 = int(input("Introduzca el primer digito "))
	num2 = int(input("Introduzca el segundo digito "))
	print("El resultado de tu operacion es ", num1/num2)

elif x == 5:
	num1 = int(input("Introduzca el primer digito "))
	num2 = int(input("¿A que potencia desea elevarlo? "))
	print("El resultado de tu operacion es ", num1**num2)


else:
	print("Opcion no valida")



	


