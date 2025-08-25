# Las tuplas son listas inmutables.
# Tampoco se permiten extraer porciones.
# Se permite extraer indices
# Que utilidad tienen? Son mas rapidas, ocupan menos espacio, formatean strings, pueden usarse como claes en un diccionario.
# nombreTupla = ()

miTupla = ("Juan", 13, 1, 1995)
print(miTupla.index(1995))

# Empaquetado de tupla:
nombre, dia, mes, anio = miTupla

print(nombre)
print(dia)
print(anio)
print(mes)