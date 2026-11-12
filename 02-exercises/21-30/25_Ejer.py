"""
EJERCICIO 25:
Determina si un número es primo. Usa
el bucle for para dividir el número por sus
posibles divisores
"""

num: int = int(input("Ingrese su numero para determinar si es primo: "))
es_primo: bool = True

for i in range(2, num):
    if num % i == 0:
        es_primo = False
        break

if es_primo:
    print(f"El número {num} es primo.")
else:
    print(f"El número {num} no es primo.")
