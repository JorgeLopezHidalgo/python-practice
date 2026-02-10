#Tuplas: coleecion ordenada e inmutable de elementos que permiten duplicados

#Indice 
tecnologias = ("Python", "Java", "Go")
print(tecnologias)
print(tecnologias[1])

print(len(tecnologias))
print(type(tecnologias))

tupla = ("Python", 23, True)

print(tupla)
print(len(tupla))

x , y , z = tupla #Desempaquetado de tuplas
print(x)
print(y)    
print(z)

tupla1= (1,2,3)
tupla2= (4,5,6)
tupla3= tupla1 + tupla2
print(tupla3)

print(tupla1*2)  #Repite la tupla 2 veces

for item in tupla:
    print(item)

print("-----------")
tuplaAModificar= ("Manzana", "Naranja", "Kiwi")
listaComidin = list(tuplaAModificar)
print(listaComidin)
listaComidin.append("Mango")

tuplaAModificar= tuple(listaComidin)
print(tuplaAModificar)
