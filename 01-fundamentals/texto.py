from token import MINUS


print("Hola mundo")

ingles= "I'm Jorge"

multiples= """ Hola
Mundo 
desde 
las 
comillas 
triples"""

print(ingles)
print(multiples)    

palabra = "Murcielago"
print(len(palabra))  # Output: 10

texto= "Este curso es de Fundamentos de Python"
estaIncluido= "Python" in texto
noEstaIncluido= "Java" not in texto
print(estaIncluido)  # Output: True
print(noEstaIncluido)  # Output: True

mayusculas= texto.upper()
minusculas= texto.lower()
print(mayusculas)
print(minusculas)   

espacios= "               Este es el texto         "
print(espacios)
sinEspacios= espacios.strip()
print(sinEspacios)
