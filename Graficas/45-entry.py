# Video 45 - Entry

from tkinter import *

raiz = Tk()

miFrame = Frame(raiz, width=1200, height=600)
miFrame.pack()

minombre = StringVar()

# Cuadros de textos (Entry)
cuadroNombre = Entry(miFrame, textvariable=minombre)
cuadroNombre.grid(row=0, column=1)
cuadroNombre.config(fg="blue", justify="center")

cuadroPass = Entry(miFrame)
cuadroPass.grid(row=1, column=1)
cuadroPass.config(show="*")

cuadroApellido = Entry(miFrame)
cuadroApellido.grid(row=2, column=1)


cuadroDireccion = Entry(miFrame)
cuadroDireccion.grid(row=3, column=1)

textoComentario = Text(miFrame, width=16, height=5)
textoComentario.grid(row=4, column=1, padx=10, pady=10)


scrollVert = Scrollbar(miFrame, command=textoComentario.yview)
scrollVert.grid(row=4, column=2, sticky="nsew")

textoComentario.config(yscrollcommand=scrollVert.set, bg="lightblue")

# Etiquetas (Label)
nombreLaBEL = Label(miFrame, text="Nombre:")
nombreLaBEL.grid(row=0, column=0, sticky="e", padx=10, pady=10)

passLaBEL = Label(miFrame, text="Contraseña:")
passLaBEL.grid(row=1, column=0, sticky="e", padx=10, pady=10)

apellidoLaBEL = Label(miFrame, text="Apellido:")
apellidoLaBEL.grid(row=2, column=0, sticky="e", padx=10, pady=10)


direccionLaBEL = Label(miFrame, text="Dirección:")
direccionLaBEL.grid(row=3, column=0, sticky="e", padx=10, pady=10)

comentariosLaBEL = Label(miFrame, text="Comentarios:")
comentariosLaBEL.grid(row=4, column=0, sticky="e", padx=10, pady=10)



def codigoBoton():
    minombre.set("Eze")


botonEnvio = Button(raiz, text="Enviar", command=codigoBoton)
botonEnvio.pack()


raiz.mainloop()