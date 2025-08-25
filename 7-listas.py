# Sintaxis basica de listas en python
miLista = ["Maria", 5, True, 78.35]

# miLista.insert(2, "Sandra") # Agrega elementos en el indice que yo indico
# miLista.extend() # Agrega muchos elementos en el final (es como concatenar otra lista)

miLista2 = ["Raul", "Carlos", "Ana"]
miLista3 = (miLista + miLista2) * 3
print(miLista3)