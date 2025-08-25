# 1. Funcion que sume todos los elementos de una lista.
# def sumarElementos(lista):
#     return sum(lista)

# numeros = [2, 4, 6, 8, 10]
# print(sumarElementos(numeros))









# 2. Función que reciba una tupla y devuelva el primer y último elemento
# def primeroUltimo(tupla):
#     return (tupla[0], tupla[-1])

# miTupla = ("a", 4, 8, "v", 7)
# print(primeroUltimo(miTupla))









# 3. Función que reciba un diccionario y devuelva solo las claves
# def devolverClaves(diccionario):
#     return list(diccionario.keys())

# miDiccionario = {"a":1, "b":2, "c":3}
# print(devolverClaves(miDiccionario))









# 4. Función que reciba una lista y devuelva una lista sin repetidos
# def eliminar_duplicados(lista):
#     return list(set(lista))

# numeros = [1, 2, 3, 3, 2, 6, 7, 1, 9]
# print(eliminar_duplicados(numeros))







# 5. Función que reciba un diccionario y una clave, y devuelva el valor
# def obtener_valor(diccionario, clave):
#     return diccionario.get(clave, "Clave no encontrada")

# miDiccionario = {"a":1, "b":2, "c":3}
# print(obtener_valor(miDiccionario, "d"))






# GENERADORES
# 1 Crea un generador multiplos(n, limite) que devuelva los múltiplos de n hasta limite.
# def multiplos(num, limite):
#     i = 1

#     while num * i <= limite:
#         yield num * i
#         i+=1

# gen = multiplos(3, 20)
# print(list(gen))



# 2. Crea un generador reunir_grupos() que devuelva los elementos de tres listas usando yield from.
# def reunir_grupos():
#     lista1 = ["Ana", "Marta", "Luisa"]
#     lista2 = ["Sanchez", "Gomez", "Parker"]
#     lista3 = [25, 19, 30]

#     yield from lista1
#     yield from lista2
#     yield from lista3

# for i in reunir_grupos():
#     print(i)








# 3.Crea una función mayor(*numeros) que devuelva el número mayor entre todos los argumentos pasados.
# def mayor(*num):
#     yield max(num)

# gen = mayor(1, 15, 18, 21, 7, 8, 17, 47)
# print(next(gen))








# 4. Usá un generador para crear los primeros n cuadrados (1, 4, 9, ...) y recorrelo con next().
def cuadrados(n):
    for i in range(1, n + 1):
        yield i * i

gen = cuadrados(9)
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))


