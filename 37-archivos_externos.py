# Video 37 y 38 - Archivos externos
# Objetivo: persistencia de datos
# Dos alternativas: 1- Manejo de archivos externos y 2- BBDD
# Fases necesarias: Creacion, Apertura, Manipulacion y Cierre

# Readlines convierte en una lista

archivo_texto = open("archivo.txt", "r+") # Lectura ye scritura

# print(archivo_texto.readlines())

lista_texto = archivo_texto.readlines()

lista_texto[1] = "Esta linea ha sido incluida desde el exterior\n"

archivo_texto.seek(0)

archivo_texto.writelines(lista_texto)

archivo_texto.close()




