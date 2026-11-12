"""
EJERCICIO 33:
Determina si un año es biciesto
Regla de Negocio:
    - Divisible por 4.
    - No divisible por 100.
    - Divisible por 400.
"""


def es_bisiesto(anio: int) -> bool:
    if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
        print("Es bisiesto")
        return True
    else:
        print("No es bisiesto")
        return False


anio = int(input("Introduce un año: "))
es_bisiesto(anio)
