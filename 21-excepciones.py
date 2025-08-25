# Son errores en tiempom de ejecucion. La sintaxis del codigo es correcta pero durante la ejecucion ha ocurrido "algo inesperado"
# El programa se cae a la altura de la linea que genera el error
# El tipo de errores de ejecucion se pueden controlar para que la ejecucion del programa continue
# Video 2: finaly
# Video 3: Lanzamiento de excepciones: 
# Instruccion Raise
# Creacion de excepciones propias (Mas adelante cuando se vea POO)

# def divide(n1, n2):
#     try:
#         return n1 / n2
#     except ZeroDivisionError:
#         print("No se puede dividir por 0")
#         return "Intente con otro numero distinto."

# Lineas de codigo que pueden ocasionar error
# while True:
#     try:
#         n1 = int(input("introduce un numero: "))
        
#         n2 = int(input("introduce otro numero: "))
#         break

#     except ValueError:
#         print("Los valores introducidos no son correctos. Intentalo de nuevo.")




# def divide2():
#     try:

#         op1 = float(input("Introduce el primer numero: "))
#         op2 = float(input("Introduce el segundo numero: "))

#         print("La division es: " + str(op1/op2))
    
#     except ValueError:
#         print("El valor introducido es erroneo.")
    
#     except ZeroDivisionError:
#         print("No se puede dividir por 0!")
    
#     finally:
#         print("Calculo finalizado")

# divide2()




# def evaluaEdad(edad):

#     if edad < 0:
#         raise ValueError("No se permiten edades negativas")

    
#     if edad < 20:
#         return "Eres muy joven"
#     elif edad < 40:
#         return "Eres joven"
#     elif edad < 65:
#         return "Eres maduro"
#     elif edad < 100:
#         return "Cuidate..."

# print(evaluaEdad(-15))

import math

def calculaRaiz(num1):
    if num1 < 0:
        raise ValueError ("El numero no puede ser negativo")
    
    else:
        return math.sqrt(num1)

op1 = int(input("Introduce un numero: "))

try:
    print(calculaRaiz(op1))
except ValueError as ErrorDeNumeroNegativo:
    print(ErrorDeNumeroNegativo)


print("Programa terminado")