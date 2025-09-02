import tkinter as tk
from tkinter import ttk, END
from funciones import pedir_turnos, cancelar_turnos

root = tk.Tk()
root.title("Gestor de turnos")
root.geometry("450x350")
root.resizable(0, 0)

main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

frame_form = tk.Frame(main_frame)
frame_form.pack(fill="x", pady=(0, 20))

# Etiqueta y campo de entrada para el nombre
label_nombre = tk.Label(frame_form, text="Nombre:")
label_nombre.grid(row=0, column=0, padx=5, pady=5)
entry_nombre = tk.Entry(frame_form)
entry_nombre.grid(row=0, column=1, padx=5, pady=5)

# Etiqueta y campo de entrada para el apellido
label_apellido = tk.Label(frame_form, text="Apellido:")
label_apellido.grid(row=1, column=0, padx=5, pady=5)
entry_apellido = tk.Entry(frame_form)
entry_apellido.grid(row=1, column=1, padx=5, pady=5)

# Etiqueta y campo de entrada para el DNI
label_dni = tk.Label(frame_form, text="DNI:")
label_dni.grid(row=2, column=0, padx=5, pady=5)
entry_dni = tk.Entry(frame_form)
entry_dni.grid(row=2, column=1, padx=5, pady=5)

# Etiqueta y campo de entrada para la fecha
label_fecha = tk.Label(frame_form, text="Fecha (DD/MM/AAAA):")
label_fecha.grid(row=3, column=0, padx=5, pady=5)
entry_fecha = tk.Entry(frame_form)
entry_fecha.grid(row=3, column=1, padx=5, pady=5)

# Etiqueta y campo de entrada de hora
label_hora = tk.Label(frame_form, text="Hora (HH:MM):")
label_hora.grid(row=4, column=0, padx=5, pady=5)
entry_hora = tk.Entry(frame_form)
entry_hora.grid(row=4, column=1, padx=5, pady=5)

# Etiqueta y entrada de area medica
label_area = tk.Label(frame_form, text="Area Medica:")
label_area.grid(row=5, column=0, padx=5, pady=5)
combo_area = ttk.Combobox(frame_form, values=["Cardiología", "Traumatologia", "Pediatría", "Clínica"])
combo_area.grid(row=5, column=1, padx=5, pady=5)
combo_area.current(3)

# Area de botones
frame_buttons = tk.Frame(frame_form, pady=30)
frame_buttons.grid(row=6, columnspan=2)


# Boton pedir turno
btn_guardar = tk.Button(frame_buttons, text="Pedir turno", width=15, bg="lightgreen", command=lambda: pedir_turnos(entry_nombre, entry_apellido, entry_dni, entry_fecha, entry_hora, combo_area))
btn_guardar.pack(side="left", padx=(80, 15), pady=20, expand=True)


# Boton cancelar
btn_cancelar = tk.Button(frame_buttons, text="Cancelar", width=12, bg="lightcoral", command=lambda:cancelar_turnos(entry_nombre, entry_apellido, entry_dni, entry_fecha, entry_hora, combo_area))
btn_cancelar.pack(side="right", padx=(15, 80),pady=20, expand=True)


root.mainloop()
# Cosas a corregir
# - Que 2 personas no puedan tener turnos en la misma fecha y hora en la misma area
# - Agregar un campo para el teléfono
# - Mejorar la interfaz gráfica
