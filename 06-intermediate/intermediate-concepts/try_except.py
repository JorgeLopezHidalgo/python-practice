class DivisionError(Exception):
    """Error en operacion"""
    pass




a = 0
b = 0

try:
    a = int(input("Digita un numero"))
    b = int(input("Digita un numero"))
    if b == 2:
        raise Exception("No esta permitido el calculo por 2")
    resultado = a / b
except ValueError:
    print("El valor que digito no es un numero valido")
except ZeroDivisionError:
    print("No esta permitido dividir por 0")
finally:
    print("Print desde finally")

print("Este es otro finally")
