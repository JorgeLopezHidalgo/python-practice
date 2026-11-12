"""
EJERCICIO 32:
Pide un número y comprueba si el
número es par o impar utilizando
if y modulo.
"""


def verificar_paridad() -> None:
    try:
        numero = int(input("Introduce un numero: "))

        if numero % 2 == 0:
            print("El numero es par.")
        else:
            print("El numero es impar.")
    except ValueError:
        print("Por favor, introduce un número entero válido.")


verificar_paridad()
