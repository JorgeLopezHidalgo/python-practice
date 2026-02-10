#Diccionario

diccionario= {
	"llave1": "valor1",
	"llave2": "valor2",
	"llave3": "valor3",
}

z= diccionario["llave1"]
print(z)

#modificacion de un elemento 
diccionario ["llave2"]= "valor_dos"
print(diccionario)

#longitud
print(len(diccionario))

#Agregar elementos
diccionario["llave4"]= "valor4"

print(diccionario)

#quitar elementos
diccionario.pop("llave4")

print(diccionario)

#vaciar diccionario
diccionario.clear()
print(diccionario)





















