import Vehiculo

class trailer(Vehiculo.vehiculo):
	marca = "VM"

class coche(Vehiculo.vehiculo):
	marca = "VM"
	radio= False 
	cantidad= 12

	def __init__(self,tapetes,numCristales):
		self.tapetes = tapetes
		self.numCristales= numCristales
	@staticmethod 
	def disponibilidad():
		return coche.cantidad<10

	@classmethod
	def meterBocinas(numBocinas):
		if not coche.radio:
			return "no puedes meter bocinas"
		else:
			return "que suene!"

jetta = coche (4,10)
nuevoTrailer = trailer("Rojo")

print(trailer.llantas)
print(coche.llantas)