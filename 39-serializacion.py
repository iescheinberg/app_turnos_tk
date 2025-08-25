# Video 39 - Que es Serializacion?
# La serialización es el proceso de convertir un objeto en un formato que se puede almacenar o transmitir y luego reconstruir más tarde. En Python, esto se puede hacer utilizando módulos como `pickle` o `json`.
# Pickle.
# dump(), load()


import pickle

# fichero = open("lista_nombres", "rb")

# lista = pickle.load(fichero)

# print(lista)


# Video 40: Serializar objetos:

class Vehiculos():

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.enmarcha = False
        self.acelera = False
        self.frena = False
    
    def arrancar(self):
        self.enmarcha = True
    
    def acelerar(self):
        self.acelera = True
    
    def frenar(self):
        self.frena = True
    
    def estado(self):
        print(F"Marca: {self.marca}\nModelo: {self.modelo}\nEn Marcha: {self.enmarcha}\nAcelerando: {self.acelera}\nFrena: {self.frena}")

coche1 = Vehiculos("Mazda", "MX-5")
coche2 = Vehiculos("Seat", "Leon")
coche3 = Vehiculos("Renault", "Megane")

coches = [coche1, coche2, coche3]

fichero = open("losCoches", "wb")

pickle.dump(coches, fichero)
fichero.close()

del(fichero)

ficheroApertura = open("losCoches", "rb")

misCoches = pickle.load(ficheroApertura)
ficheroApertura.close()

for c in misCoches:
    c.estado()