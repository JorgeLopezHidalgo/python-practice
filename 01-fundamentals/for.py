palabra= "Python"

for letra in palabra:
    print(letra)
adjetivos = ["Rica","Saludable"]
frutas = ["Manzana", "Naranja","Kiwi","Mango"]

for fruta in frutas:
    for adjetivo in adjetivos: 
        print(fruta, adjetivo)



# for fruta in frutas: 
#     if fruta == "Naranja":
#         continue  # Salta la iteracion cuando la fruta es Naranja
#     print(fruta)
# else:
#     print("Ya hemos terminado el bucle for")


print("--------------------")
    # Range 
#Comienza desde el cero y termina en el número que asignemos sin uncluirlo
#for i in range(10): 
    #print(i)

#for i in range(3,5): 
 #   print(i)    

#for i in range(0,10,2):
    #print(i)

for i in range(10):
    pass  # No hace nada y continua con el codigo; Para ignorar la estructura for hasta tanto definamos que comportamiento se espera