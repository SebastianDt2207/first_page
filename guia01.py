import tkinter as tk
from tkinter import messagebox, ttk

ventana = tk.Tk() # Crea la ventana principal de la aplicación
ventana.title('Mi primera aplicacion')
ventana.geometry('350x200')  # Define tamaño y posicion inicial de la ventana

def saludar():
    messagebox.showinfo('Saludo', '¡Bienvenido a Python!')

etiqueta = ttk.Label(
    ventana,
    text='Aprendiendo Tkinter'
)
etiqueta.pack(pady=20)

# crea un botón interactivo
boton = ttk.Button(
    ventana,
    text='Saludar',
    command=saludar  # Relaciona el botón con la función saludar
)
boton.pack(pady=10)

# Mantener la ventana abierta
ventana.mainloop()  #Inicia el ciclo de eventos para que la aplicación responda a las interacciones del usuario.