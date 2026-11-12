"""
EJERCICIO 24:
Calcula el factorial de un número dado
utilizando un bucle while.
"""

num: int = int(input("Ingrese un número para calcular su factorial: "))

factorial: int = 1
i: int = 1

while i <= num:
    factorial *= i
    i += 1

print(f"El factorial de {num} es: {factorial}")
