import tkinter as tk
from tkinter import messagebox 
import datetime
import openpyxl
from openpyxl import Workbook
import csv
import os


# Funciones Botones
def pedir_turnos(entry_nombre, entry_apellido, entry_dni, entry_fecha, entry_hora, combo_area):
    nombre = entry_nombre.get().strip().title()
    apellido = entry_apellido.get().strip().title()
    dni = entry_dni.get().strip()
    fecha = entry_fecha.get().strip()
    hora = entry_hora.get().strip()
    area = combo_area.get().strip()

    # Valido que todos los campos contengan informacion
    if not (nombre and apellido and dni and fecha and hora and area):
        messagebox.showerror("Error", "Todos los campos son obligatorios.")
        return
    
    # Valido DNI numerico
    if not dni.isdigit():
        messagebox.showerror("Error", "El DNI debe contener solo números.")
        return
    
    # Valido fecha
    try:
        fecha_dt = datetime.datetime.strptime(fecha, "%d/%m/%Y").date()
        if fecha_dt < datetime.date.today():
            messagebox.showerror("Error", "La fecha no puede ser anterior a hoy.")
            return
    except ValueError:
        messagebox.showerror("Error", "La fecha debe tener formato DD/MM/AAAA.")
        return
    
    # Valido días de entre semana
    if fecha_dt.weekday() >= 5:
        messagebox.showerror("Error", "No se pueden pedir turnos los fines de semana.")
        return
    
    # Valido la hora
    try:
        hora = datetime.datetime.strptime(hora, "%H:%M").time()
    except ValueError:
        messagebox.showerror("Error", "La hora debe tener el formato HH:MM (24h).")
        return
    
    # Valido horarios para solicitar turnos
    if hora < datetime.datetime.strptime("06:00", "%H:%M").time() or hora > datetime.datetime.strptime("21:00", "%H:%M").time():
        messagebox.showerror("Error", "Turnos habilitados unicamente de 06:00hs a 21:00hs.")
        return

    
    # Si todo es correcto, guardo el turno
    exito = guardar_turno_excel(nombre, apellido, dni, fecha, hora, area)
    if exito:    
        messagebox.showinfo("Exito", "Turno reservado correctamente.")





def cancelar_turnos(entry_nombre, entry_apellido, entry_dni, entry_fecha, entry_hora, combo_area):
    entry_nombre.delete(0, tk.END)
    entry_apellido.delete(0, tk.END)
    entry_dni.delete(0, tk.END)
    entry_fecha.delete(0, tk.END)
    entry_hora.delete(0, tk.END)
    combo_area.current(3)



# Funcion guardar turnos en excel
def guardar_turno_excel(nombre, apellido, dni, fecha, hora, area):
    carpeta_base = os.path.dirname(os.path.abspath(__file__))
    archivo = os.path.join(carpeta_base, 'turnos.xlsx')

    # Verifico si el archivo ya existe
    if os.path.exists(archivo):
        libro = openpyxl.load_workbook(archivo)
        hoja = libro.active
    
    else:
        libro = Workbook()
        hoja = libro.active
        hoja.append(['Nombre', 'Apellido', 'DNI', 'Fecha', 'Hora', 'Área'])
    
    # Convierto fecha y hora en objetos datetime para comparar
    fecha_dt = datetime.datetime.strptime(fecha, "%d/%m/%Y").date()
    hora_dt = datetime.datetime.strptime(str(hora), "%H:%M:%S").time() if isinstance(hora, datetime.time) else datetime.datetime.strptime(hora, "%H:%M").time()
    turno_nuevo = datetime.datetime.combine(fecha_dt, hora_dt)
    
    # Valido si existe duplicado
    for fila in hoja.iter_rows(min_row=2, values_only=True):
        nombre_existente, apellido_existente, dni_existente, fecha_existente, hora_existente, area_existente = fila

        # Convertir fecha y hora de los turnos ya guardados
        fecha_existente_dt = datetime.datetime.strptime(str(fecha_existente), "%d/%m/%Y").date()
        try:
            hora_existente_dt = datetime.datetime.strptime(str(hora_existente), "%H:%M").time()
        except ValueError:
            hora_existente_dt = datetime.datetime.strptime(str(hora_existente), "%H:%M:%S").time()
        turno_existente = datetime.datetime.combine(fecha_existente_dt, hora_existente_dt)

        # Validación 1: mismo paciente, misma fecha y hora
        if str(dni_existente) == dni and fecha_existente_dt == fecha_dt and hora_existente_dt == hora_dt:
            messagebox.showerror("Error", "Esta persona ya posee un turno reservado para esta fecha y hora.")
            return
        
        # Validación 2: misma area, fecha y horario (distinto paciente)
        if area_existente == area and fecha_existente_dt == fecha_dt and hora_existente_dt == hora_dt:
            messagebox.showerror("Error", f"Ya existe un turno reservado en {area} el {fecha} a las {hora}.")
            return

        # Validación 3: misma area, fecha y diferencia de < 1 hora:
        if area_existente == area and fecha_existente_dt == fecha_dt:
            diferencia = abs((turno_nuevo - turno_existente).total_seconds())
            if diferencia < 3600:
                messagebox.showerror("Error", f"No se puede asignar turno en el area {area} con menos de 1 hora de diferencia.")
                return


    # Agrego el nuevo turno
    hoja.append([nombre, apellido, dni, fecha, hora.strftime("%H:%M"), area])

    # Ajusto ancho de columnas automaticamente (opcional)
    for col in hoja.columns:
        max_length = 0
        columns = col[0].column_letter
        for cell in col:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        hoja.column_dimensions[columns].width = max_length + 2
    
    # Guardo el archivo
    libro.save(archivo)
    print("Turno guardado exitosamente en: ", os.path.abspath(archivo))
    return True