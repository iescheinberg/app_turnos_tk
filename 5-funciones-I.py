# def suma(num1, num2):
#     resultado = num1 + num2
#     return resultado

# almacena_resultado = suma(5, 8)
# print(almacena_resultado)


# Ejercicios
# def calculadora(n1, n2, op):
#     if(op == '+'):
#         r = n1 + n2
#         return r
#     elif(op == '-'):
#         r = n1 - n2
#         return r
#     elif(op == '*'):
#         r = n1 * n2
#         return r
#     elif(op == '/'):
#         r = n1 / n2
#         return r
#     else:
#         return "Opción onvalida."

# print(calculadora(7, 5, "+"))
# print(calculadora(7, 5, "-"))
# print(calculadora(7, 3, "*"))
# print(calculadora(12, 6, "/"))
# print(calculadora(7, 5, ";"))


# def contarVocales(palabra):
#     vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
#     cont = 0
#     for letra in palabra:
#         if letra in vocales:
#             cont+=1
#     return cont

# print(contarVocales("Programacion"))



# def max_min(tupla):
#     maximo = max(tupla)
#     minimo = min(tupla)
#     return (maximo, minimo)

# numeros = (2, 5, 7, 9)
# print(max_min(numeros))