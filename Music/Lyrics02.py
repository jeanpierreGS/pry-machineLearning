import tkinter as tk
from tkinter import messagebox

# Lista de letras (1 línea por "Aceptar")
letras = [
    "En un lugar de la Mancha, de cuyo nombre no quiero acordarme,",
    "No ha mucho tiempo que vivía un hidalgo de los de lanza antigua,",
    "Rocín flaco y galgo corredor.",
    "Una olla de algo más vaca que carnero,",
    "Un viejo rocín, y un perro que le acompañaba."
]

indice = 0

def mostrar_siguiente():
    global indice
    if indice < len(letras):
        # Actualiza el texto MOSTRANDO SOLO UNA LÍNEA (sin añadir)
        etiqueta_letra.config(text=letras[indice])
        indice += 1
    else:
        etiqueta_letra.config(text="🎶 Fin de la canción")

# ----- VENTANA PRINCIPAL -----
ventana = tk.Tk()
ventana.title("nameSong - Singer (Lyrics)")
ventana.geometry("500x200")  # Tamaño más compacto


# Estilo mejorado (texto centrado y legible)
etiqueta_letra = tk.Label(
    ventana,
    text="Pulsa 'Aceptar' para generar la letra",
    font=("Arial", 14),
    wraplength=450,
    justify="center",
    pady=40
)
etiqueta_letra.pack()

boton = tk.Button(
    ventana,
    text="Aceptar",
    command=mostrar_siguiente,
    font=("Arial", 12),
    bg="#0FF117",
    fg="white",
    padx=20
)
boton.pack()

ventana.mainloop()
