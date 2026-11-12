"""
EJERCICIO 27:
Imprime los primeros 10 números de la
serie fibonacci utilizando bucle for
"""


def fibonacci(n: int) -> list:
    fib_sequence: list = [0, 1]  # Lista para almacenar la serie fibonacci

    for i in range(2, n):
        next_number: int = (
            fib_sequence[i - 1] + fib_sequence[i - 2]
        )  # Calcula el siguiente número de la serie
        fib_sequence.append(next_number)  # Agrega el siguiente número a la lista
    return fib_sequence


# Imprime los primeros 10 números de la serie fibonacci
print(fibonacci(10))
