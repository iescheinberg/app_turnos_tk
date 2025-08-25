# POO
# Conceptos
# Que utilizadad tiene un metodo encapsulado?
# Herencia

# class Coche():

#     def __init__(self):
#         self.__largoChacis = 250
#         self.__anchoChasis = 120
#         self.__ruedas  = 4
#         self.__enmarcha = False
    

#     def arrancar(self, arrancamos):
#         self.__enmarcha = arrancamos

#         if (self.__enmarcha):
#             chequeo = self.__chequeo_interno()

#         if (self.__enmarcha and chequeo):
#             return "El coche esta en marcha"
#         elif (self.__enmarcha and chequeo == False):
#             return "Algo ha ido mal en el chequeo. No podemos arrancar"
#         else:
#             return "El coche esta parado"
    
#     def estado(self):
#         print(f"El coche tiene {self.__ruedas} ruedas. Un ancho de {self.__anchoChasis} y un largo de {self.__largoChacis}")
    
#     def __chequeo_interno(self):
#         print("realizando chequeo interno...")

#         self.gasolina = "ok"
#         self.aceite = "ok"
#         self.puertas = "cerradas"

#         if(self.gasolina == "ok" and self.aceite == "ok" and self.puertas == "cerradas"):
#             return True
#         else:
#             return False


# -----------------------------------------------------------------------------------------------------


# miCoche = Coche()
# print(miCoche.arrancar(True))
# miCoche.estado()




# print("------------------ A continuacion creamos el segundo objeto ------------------")

# miCoche2 = Coche()
# print(miCoche2.arrancar(False))
# miCoche2.estado()



# -----------------------------------------------------------------------------------------
# Herencia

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


class Furgoneta(Vehiculos):
    def carga(self, cargar):
        self.cargado = cargar
        if (self.cargado):
            return "La furgoneta esta cargada"
        else:
            return "La furgoneta noe sta cargada"

class Moto(Vehiculos):
    hcaballito = ""
    def caballito(self):
        self.hcaballito = "Voy haciendo el caballito"

    def estado(self):
        print(F"Marca: {self.marca}\nModelo: {self.modelo}\nEn Marcha: {self.enmarcha}\nAcelerando: {self.acelera}\nFrena: {self.frena}\n{self.hcaballito}")


class VElectricos(Vehiculos):
    def __init__(self, marca, modelo):
        super().__init__(marca, modelo)
        self.autonomia = 100
    
    def cargarEnergia(self):
        self.cargando  = True

miMoto = Moto("Honda", "CBR")

# miMoto.caballito()
# miMoto.estado()


# Video 30
# Sobre escritura de metodos
# Herencia multiple


# miFurgoneta = Furgoneta("Renault", "Kangoo")
# miFurgoneta.arrancar()
# miFurgoneta.estado()
# print(miFurgoneta.carga(True))


class BicicletaElectrica(VElectricos, Vehiculos):
    pass



miBici = BicicletaElectrica("Top Mega", "Thor")
miBici.estado()


# --------------------------------------------------------------------------------------------------------------
# Video 31
# Herencia (super(), isinstance())

class Persona():
    def __init__(self, nombre, edad, lugar_residencia):
        self.nombre = nombre
        self.edad = edad
        self.lugar = lugar_residencia
    
    def descripcion(self):
        print(f"Nombre: {self.nombre},Edad: {self.edad},Residencia: {self.lugar}")


class Empleado(Persona):
    def __init__(self, salario, antiguedad, nombre_empleado, edad_empleado, _residencia_empleado):
        super(). __init__(nombre_empleado, edad_empleado, _residencia_empleado)
        self.salario = salario
        self.antiguedad = antiguedad
    
    def descripcion(self):
        super().descripcion()
        print(f"Salario: {self.salario}, Antiguedad: {self.antiguedad}")


Manuel = Persona("Manuel", 55, "Colombia")

# Manuel.descripcion()
# print(isinstance(Manuel, Empleado))


# Video 32
# Polimorfismo

class Coche():
    def desplazamiento(self):
        print("Me desplazo utilizando cuatro ruedas")


class Moto():
    def desplazamiento(self):
        print("Me desplazo utilizando dos ruedas")


class Camion():
    def desplazamiento(self):
        print("Me desplazo utilizando seis ruedas")


def desplazamientoVehiculo(vehiculo):
    vehiculo.desplazamiento()



miVehiculo = Moto()

desplazamientoVehiculo(miVehiculo)