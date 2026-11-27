import tkinter as tk
from tkinter import messagebox, ttk

ventana = tk.Tk() # Crea la ventana principal de la aplicación
ventana.title('Saludo interactivo')
ventana.geometry('360x180')

def saludar():    # Funcion invocada cuando se hace click
    nombre = entrada.get().strip()
    if not nombre:  # Comprobar que existia un nombre
        messagebox.showwarning('Dato requerido', 'Ingrese su nombre')  # Mostrar mensaje de advertencia
        return   # Detener el procesamiento si está vacio
    messagebox.showinfo('Saludo', f'¡Hola, {nombre}!')  # Mostrar mensaje de saludo

ttk.Label(ventana, text='Nombre:').pack(pady=(16,4))  # Etiqueta para el campo de entrada
entrada = ttk.Entry(ventana)  # Campo de una linea
entrada.pack(padx=20, fill='x')  # Empaquetar con relleno horizontal y margen lateral
ttk.Button(ventana, text='Saludar', command=saludar).pack(pady=12)
ventana.mainloop() # Ejecuta interfaz