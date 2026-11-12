"""
EJERCICIO 30:
Calcula la suma de todos los elementos de una lista usando un bucle for.
"""

numeros = list(
    map(int, input("Ingrese una lista de números separados por espacios: ").split())
)
suma: int = 0
for numero in numeros:
    suma += numero

print(f"La suma de todos los elementos de la lista es: {suma}")
