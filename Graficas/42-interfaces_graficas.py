# Video 42 - Interfaces graficas
# TKinter
# WxPython
# PyQT
# PyGTK
# Tkinter es un puente entre Python y la libreria TCL/TK

# Video 44 - Label: Tiene como unica finalidad mostrar texto, no se puede interactuar con él.

from tkinter import *

raiz = Tk()

raiz.title("Ventana de pruebas")

# raiz.resizable(0, 0)

raiz.iconbitmap("F:\Programacion\Python\Pildoras\Graficas\caracol.ico")

# raiz.geometry("450x350")

raiz.config(bg="green")

miFrame = Frame()

miFrame.pack(fill="both")

miFrame.config(bg="beige")

miFrame.config(width=400, height=350)

miFrame.config(bd=10)
miFrame.config(relief="groove")

miFrame.config(cursor="pirate")

raiz.mainloop()