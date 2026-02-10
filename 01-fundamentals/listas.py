# #Listas: Las listas son ordenadas, modificables y permiten elementos duplicados.

# frutas= ["Manzana", "Naranja", "Kiwi", "Mango"]
# print(frutas)
# print(type(frutas))  # Output: <class 'list'>

# frutas[1]="Banana"

# print(frutas[1])  
# print(frutas)


# lista=["Jorge", 23, True]
# print(lista)
# print(len(lista))  
# print(len(frutas))


# print(frutas[1:])

# if "Manzana" in frutas:
#     print("La manzana está en la lista de frutas")

#Indices       0        1        2
from calendar import c


vehiculos = ["Auto", "Moto", "Camioneta"]

#Metodos de listas
#Append: Agrega un elemento al final de la lista
vehiculos.append("Bicicleta")
print(vehiculos)

#Insert: Agrega un elemento en la posición que indiquemos
vehiculos.insert(1,"Camión")
print(vehiculos)
#Remove: Elimina el primer elemento con el valor indicado
vehiculos.remove("Moto")
print(vehiculos)
#Pop: Elimina el elemento en la posición indicada (por defecto el último) y lo retorna
vehiculos.pop(1)
print(vehiculos)
#sort: Ordena la lista alfabéticamente
vehiculos.sort()
print(vehiculos)
#Reverse: Invierte el orden de la lista
vehiculos.reverse()
print(vehiculos)


#Unir listas 
coleccion1=[1,2,3]
coleccion2=[4,5,6]

coleecion3=coleccion1 + coleccion2
print(coleecion3)

#extend: Agrega los elementos de una lista al final de otra lista
coleccion1.extend(coleccion2)
print(coleccion1)