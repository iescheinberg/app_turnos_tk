# Generadores son estructuras que extraen valores de una funcion y se almacenan en objetos iterables.
# Que ventajas tienen? Son mas eficientes (menos recursos), 
# def generarPares(limite):
#     num = 1

#     while num < limite:
#         yield num *2

#         num += 1
# devuelvePares = generarPares(10)

# print(next(devuelvePares))

# print("Aqui podria ir mas codigo...")

# print(next(devuelvePares))
# print("Aqui podria ir mas codigo...")

# print(next(devuelvePares))

# def devuelve_ciudades(*ciudades):
#     for elemento in ciudades:
#         # for subelemento in elemento:
#         yield from elemento


# ciudades_devueltas = devuelve_ciudades("Madrid", "Barcelona", "Bilbao", "Valencia")

# print(next(ciudades_devueltas))
# print(next(ciudades_devueltas))
