"""
EJERCICIO 21:
Genera una tabla de multiplicar de un
número dado usando for.
"""

num = int(input("Ingrese un numero para generar su tabla de multiplicar:"))

for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")
