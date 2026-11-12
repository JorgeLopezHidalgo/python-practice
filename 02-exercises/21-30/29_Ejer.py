"""
EJERCICIO 29:
Encuentra el menor de una lista de números usando la función min().
"""

numeros = list(
    map(int, input("Ingrese una lista de números separados por espacios: ").split())
)
print(f"El numero menor de la lista es: {min(numeros)}")
