#control de flujo
numero_uno= 15
numero_dos= 16

#if simple
if numero_dos > numero_uno:
	print ("El segundo es mayor")#es importante la identacion para agregar mas condiciones

#if else 
if numero_dos> numero_uno:
	print("el segundo es mayor")
else:
	print("el segundo es menor")

#Elif
if numero_dos > numero_uno:
	print("El segundo es mayor")
elif numero_dos == numero_uno:
	print("son iguales")
else:
	print("El segundo es menor")

#if anidado
if numero_uno> 10:
	print("el numero esta arriba de diez. ")
	if numero_uno > 20:
		print("y tambien esta arriba de veinte")
	else:
		print("Pero es menor de veinte")



if numero_dos> numero_uno: print("El segundo numero es mayor")

#And (conjunción)
#Ambas deben de ser verdaderas para que todo sea verdadero
if numero_dos> numero_uno and numero_uno < numero_dos:
	print("ambas son verdaderas") 


#Or (disyunción)
#Al menos una debe ser verdadero
if numero_dos> numero_uno or numero_uno> numero_dos: 
	print("es verdadero tan siquiera uno")

#WHILE
i = 0
while i<10:
	print(i)
	i+=1

#break
i = 0
while i<100:
	print(i)
	i+=1
	if i== 3:
		break
#Continue
i = 0
while i<10:
	print(i)
	i += 1
	if i==7:#si cumple con la condicion el ciclo cumple la condicion y reinicia(ignora el 7 pero se sigue al 8 )
		continue
	print(i)

#pass
"""i= 0
while i< 3:
	pass 
"""
for x in range(3):#se puede ponerla rango (7,6). no se cuenta el ultimo numero

	print(x)

#for each
lenguajes= (55, 90,1,32)

for x in lenguajes:
	if x >32:
	print(x)

diccionario = {
	"Nombre" :"Jorge", 
	"Edad" : 20,
	"Estatura": 1.8

}
for x in diccionario:
	print(x, diccionario[x])

comprension = [letra for letra in "casa"]
print(comprension)


compresion2=[numero**2 for numero in rango(6) if numero> 15]
print(
compresion2)






