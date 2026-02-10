#Funciones: es un bloque de código reutilizable que realiza una tarea específica y es reutilizable.

# def saludar(nombre,nacionalidad= "Colombia"): #ARGUMENTOS
#     print("Hola", nombre,"de", nacionalidad)

# saludar("Juan", "España") #PARÁMETROS
# saludar("María")

# def sumar(a,b):
#     return a + b

# sumar(3,5)  # Llamada a la función pero no imprime nada
# resultado = sumar(3,5)  # Guardar el valor retornado en una variable
# print(resultado)  # Imprimir el resultado

# def funccion():
#     pass  # No hace nada; sirve como marcador de posición para futuras implementaciones

def sumar(a, b):
    return a + b  # Retorno de valor

def resta(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def division(a, b):
    return a / b

resultados = sumar(10, 2), resta(5, 3), multiplicar(2, 4), division(20, 5)
print("Resultados:", resultados)
