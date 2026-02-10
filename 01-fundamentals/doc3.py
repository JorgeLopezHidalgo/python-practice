

num = int(input("Escribe el numero de la sumatoria que quieres"))
sumatoria = 0 #variable en el que se almacena 
i=1
while i <= num:
	sumatoria= sumatoria + i
	i= i+1
print("El resultado es: ", sumatoria)


def sumatoria(num):
	if num==1:
		return 1
	else:
		return num+sutomatoria(num+1)










