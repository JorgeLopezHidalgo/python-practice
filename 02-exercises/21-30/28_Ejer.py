"""
EJERCICIO 28:
Solicita al usuario una lista de números y encuentra el mayor. Usa la función incorporada max()
"""

numeros = list(
    map(int, input("Ingrese una lista de números separados por espacios: ").split())
)
print(f"El numero mayor de la lista es: {max(numeros)}")
