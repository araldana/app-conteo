"""
Prompt => Muestra un ejemplo práctico de una APP que haga un conteo 
Aplicación de Contador Simple usando Tkinter
Esta aplicación permite incrementar, decrementar y reiniciar un contador.   
"""
import tkinter as tk
from tkinter import messagebox

# --- Lógica del Contador ---

# 1. Variable de estado global para el conteo
contador = 0

def actualizar_conteo():
    """Función para actualizar la etiqueta (label) en la GUI."""
    # Usamos f-string para formatear el texto
    etiqueta_conteo.config(text=f"{contador}")

def incrementar():
    """Procedimiento para sumar 1 al contador."""
    global contador
    contador += 1
    actualizar_conteo()

def decrementar():
    """Procedimiento para restar 1 al contador, evitando números negativos."""
    global contador
    if contador > 0:
        contador -= 1
        actualizar_conteo()
    elif contador == 0:
        # Mensaje opcional cuando ya está en cero
        messagebox.showinfo("Límite", "El conteo ya está en 0.")

def reiniciar():
    """Procedimiento para establecer el contador a cero."""
    global contador
    contador = 0
    actualizar_conteo()

# --- Configuración de la Interfaz Gráfica (GUI) ---

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Contador Simple 🎯")
ventana.geometry("300x200") # Define el tamaño inicial de la ventana
ventana.configure(bg="#f0f0f0") # Color de fondo

# 2. Etiqueta para mostrar el conteo (con fuente y tamaño grande)
etiqueta_conteo = tk.Label(
    ventana, 
    text=f"{contador}", 
    font=("Arial", 40, "bold"), 
    bg="#f0f0f0",
    fg="#333333" # Color del texto
)
etiqueta_conteo.pack(pady=10) # 'pady' agrega espacio vertical

# 3. Marco (Frame) para contener los botones en una sola fila
frame_botones = tk.Frame(ventana, bg="#f0f0f0")
frame_botones.pack(pady=10)

# Botón de Incremento (+)
btn_incrementar = tk.Button(
    frame_botones, 
    text="+", 
    command=incrementar, 
    font=("Arial", 18), 
    bg="#4CAF50", # Verde
    fg="white", 
    width=5
)
btn_incrementar.pack(side=tk.LEFT, padx=5)

# Botón de Decremento (-)
btn_decrementar = tk.Button(
    frame_botones, 
    text="-", 
    command=decrementar, 
    font=("Arial", 18), 
    bg="#FF9800", # Naranja
    fg="white", 
    width=5
)
btn_decrementar.pack(side=tk.LEFT, padx=5)

# Botón de Reinicio (Reset)
btn_reiniciar = tk.Button(
    frame_botones, 
    text="Reset", 
    command=reiniciar, 
    font=("Arial", 18), 
    bg="#F44336", # Rojo  
    fg="white", 
    width=5
)
btn_reiniciar.pack(side=tk.LEFT, padx=5)

# Iniciar el bucle principal de la aplicación
ventana.mainloop()