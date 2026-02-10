class perrito:
	patas = 4
	#dormido= False
	#nombre= "Chuca"
	#edad = 8
	dientes= True
	orejas= 2
	nariz=1

	 def encriptar(self):
	 	return self._nombre


	def saltar(self):
		print("yuju!")

	def rastrear(self):
		print("encontre mota!")

	@classmethod# se puede usar incluso si no esta el objeto creado
	def ladrar(self,ladrar):#Le indicas que hacer a tu perro 
		print("wuow")
	
	@staticmethod
	def saluda(llamar,numeroTelefonico):
		print(llamar,numeroTelefonico)

	def __init__(self, nombreU, razaU, sexoU, tamanioU):
		self._nombre= nombreU
		self.raza= razaU
		self.sexo= sexoU
		self.tamaño= tamanioU
		#no puedo saber  esta informacion hasta que no se cree un perro

print("Patas de cualqueir perro:", perrito.patas)
perrito.ladrar("wuow")
perrito.ladrar("wuow")
perrito.ladrar("hola")


chihuahua = perrito("Chucha","chihuahua", "hembra", 8)
rottweiler = perrito("chacha","rottweiler", "hembra", 8)

chihuahua.dimeNombre()
chihuahua.rastrear()
chihuahua.ladrar()

print("El chihuahua se llama" +chihuahua.nombre)

chihuahua.nombre= 'Holly '
print(chihuahua.nombre)


print("el numero de patas  del rottweiler es:" +str(rottweiler.patas))





"""
chihuahua.comer()
chihuahua.ladrar()

rottweiler.comer()
rottweiler.ladrar()
"""






