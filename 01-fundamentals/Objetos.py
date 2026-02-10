#CADENAS
"""
hOLA SJDFKHHF
"""
cadena = "Ejemplo de cadena"
cade= "Universidad"
print(cadena)

cadena ="""Cadenas de varias
lineas 
que 
yo quiera"""
print(cadena)


#ACCEDER A CARACTERES
print(cadena[0])
print(cadena[3:6])#EL PRIMER NUMERO SE INCLUYE EL SEGUNDO SE EXCUYE
print(cadena[-6:-1])
"""si ocupo :: se imprime la ultima letra
Va de atras hacia delante
"""
#Longitud de la cadena 
print(len(cade))

print(cade.lower())#minúsculas
print(cade.upper())#mayusculas

subcadena = "emp" in cadena
print(subcadena)

#concatenar
num1= "1"
num2= "1"
resultado = num2+num1
print(resultado)

#format
edad = 19
pi = 3.14
lol = 89
texto = "tengo {} años. {}, {} "
print(texto.format(edad, pi, lol))


#mutabilidad
entero = 6 
print(id(entero)) 
entero += 8
print(id(entero))

#tuplas
tupla = ("elmento0","elemento1", "elemento2", "elemento3", "elemento4")
print(tupla)
print(tupla[0])
print(tupla[0:2])
print(tupla[-3::])
#Numero de elementos de la tupla (length)
print(len(tupla))

#Suma de tupla
tupla_dos = ("elemento5", "elemento6")
tupla_resultado = tupla + tupla_dos
print(tupla_resultado)

tuplsa = (2, 4.5264, "HOLA", (1, 43563, "HOLA"))
print(tuplsa)






