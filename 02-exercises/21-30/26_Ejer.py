"""
EJERCICIO 26:
Escribe un programa donde el usuario
adivine un número entre 1 y 10. Usa un
bucle while hasta que acierte
"""

import random


def adivina_numero():
    # Genera un numero aleatorio entre 1 al 10
    numero_secreto = random.randint(1, 10)
    adivinanza: int = 0

    while adivinanza != numero_secreto:
        adivinanza = int(input("Adivina el numero entre 1 y 10: "))
        if adivinanza < numero_secreto:
            print("El numero es mayor. Intenta de nuevo.")
        elif adivinanza > numero_secreto:
            print("El numero es menor. Intenta de nuevo.")
    print("¡Felicidades! Adivinaste el número.")
    return adivinanza


print(
    "Bienvenido al juego de adivinanza. Intenta adivinar el número secreto entre 1 y 10."
)

adivina_numero()
