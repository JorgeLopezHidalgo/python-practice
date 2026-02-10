#Coleccion de pares clave valor (ordenado a partir de Python 3.7)
auto ={
    "marca": "Toyota",
    "modelo": "Corolla",
    "año": 2020
}
print(auto)

print(auto["marca"])  # Acceder a un valor mediante su clave
print(auto.get("marca")) # Otra forma de acceder a un valor mediante su clave

print(auto.keys())  # Obtener todas las claves del diccionario
print(auto.values()) # Obtener todos los valores del diccionario

if "marca" in auto: 
    print("Marca es una de las propiedades del diccionario")

auto["año"]=2021  # Modificar un valor existente
print(auto)

auto["color"]="Rojo"  # Agregar un nuevo par clave-valor
print(auto) 

auto.update({"año":2022, "puertas":4})  # Actualizar varios valores a la vez
print(auto)

# #Eliminar elementos 
# auto.pop("puertas") # Elimina el par clave-valor con clave "puertas"
# print(auto)

# auto.popitem()  # Elimina el ultimo par clave-valor agregado
# print(auto)

# auto.clear()  # Elimina todos los elementos del diccionario
# print(auto)

for k in auto: #k toma las claves del diccionario
    print(k)
print("-----")
for v in auto.values(): #v toma los valores del diccionario
     print(v)

print("-----")


for k,v in auto.items(): #k toma las claves y v los valores del diccionario
    print(f"{k}: {v}")



print("--------------------")


#Diccionarios anidados
familia = {
    "hijo1" : {
        "nombre": "Pedro", 
        "edad": 8
        },
    "hijo2" : {
        "nombre": "Ana", 
        "edad": 7
        },
    "hijo3" : {
        "nombre": "Marcelo", 
        "edad": 6
        }
}

print(familia["hijo1"]["nombre"])  # Acceder al nombre del hijo1