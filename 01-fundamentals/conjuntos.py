#Conjuntos (set): Colecciones no ordenas de elementos únicos ( no se puede acceder por indice)

frutas = {"Manzana", "Naranja", "Naranja", "Mango"}
print(frutas)
print(type(frutas))  # Output: <class 'set'>
print(len(frutas))

print("Manzana" in frutas) 
print("Pera" not in frutas)

#Agregar elementos
#Add
frutas.add("Pera")
print(frutas)


#Update: agregar varios elementos a la vez
frutasTropicales={"Mango", "Piña"}
frutas.update(frutasTropicales) #Agregar listas, tuplas o conjuntos
print(frutas)

#Eliminar elementos
#Remove: Si el elemento no existe, genera un error
frutas.remove("Mango")
print(frutas)
#Discard: Si el elemento no existe, no genera error
frutas.discard("Cereza")
print(frutas)
#Pop: Elimina un elemento aleatorio
frutas.pop()
print(frutas)
#Clear: Elimina todos los elementos
frutas.clear()
print(frutas)



# conjuntos = { "Python", 156, True}
# print(conjuntos)
# print(type(conjuntos))  # Output: <class 'set'>

# for item in conjuntos:
#     print(item)

print("--------------------")


a = {"a", "b", "c"}
b = {"c", "d", "e"}

#Unión
c = a.union(b)
print(c)  # Output: {'a', 'b', 'c', 'd',e}
i = a.intersection(b)
print(i)  # Output: {'c'}