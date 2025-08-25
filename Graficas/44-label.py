# Video 44 - Label: Tiene como unica finalidad mostrar texto, no se puede interactuar con él.
from tkinter import *

root = Tk()

miFrame = Frame(root, width=500, height=400)

miFrame.pack()

miImagen = PhotoImage(file="F:/Programacion/Python/Pildoras/Graficas/felix.gif")

Label(miFrame, image=miImagen).place(x = 100, y = 200)




root.mainloop()