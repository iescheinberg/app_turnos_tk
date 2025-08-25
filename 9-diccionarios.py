# Almacena datos asociados, tipo clave:valor
# Los elementos almacenados no estan ordenados
# Se pueden almacenar todo tipo de datos, listas, tuplas, incluso otros diccionarios

# miDiccionario = {"Alemania":"Berlin", "Francia":"Paris", "Reino Unido":"Londres", "España":"Madrid"}
# print(miDiccionario["Francia"])
# print(miDiccionario["España"])

# Agregar mas elementos a un diccionario
# miDiccionario["Italia"] = "Lisboa"
# miDiccionario["Italia"] = "Roma"

# Eliminar elemento
# del miDiccionario["Reino Unido"]
# print(miDiccionario)

# miDiccionario2 = {"Alemania":"Berlin", 23:"Jordan", "Mosqueteros":3}
# print(miDiccionario2)

# Convertir tuplas en diccionarios
# miTupla = ("Francia", "España", "Reino Unido", "Alemania")
# miDiccionario = {miTupla[0]:"Paris", miTupla[1]:"Madrid", miTupla[2]:"Londres", miTupla[3]:"Berlin"}
# print(miDiccionario)
# print(miDiccionario["Francia"])

# Tuplas dentro de diccionarios
# diccionario = {23:"Jordan", "Nombre":"Michael", "Equipo":"Chicago", "anillos":(1991, 1992, 1993, 1996, 1997, 1998)}
# print(diccionario["anillos"])



# Ejercicios
# 1.Escribe una función que reciba una palabra y devuelva un diccionario con la cantidad de veces que aparece cada letra.
def contarLetras(palabra):
    contador = {}
    for letra in palabra.lower():
        if letra:
            contador[letra] = contador.get(letra, 0) + 1
    return contador

print(contarLetras("hola"))