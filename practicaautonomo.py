import random
import string
import tkinter as tk
from tkinter import messagebox

def personalizar(palabra):
    palabra = palabra.replace("a", "4")
    palabra = palabra.replace("A", "4")
    palabra = palabra.replace("e", "3")
    palabra = palabra.replace("E", "3")
    palabra = palabra.replace("i", "1")
    palabra = palabra.replace("I", "1")
    palabra = palabra.replace("o", "0")
    palabra = palabra.replace("O", "0")
    palabra = palabra.replace("s", "$")
    palabra = palabra.replace("S", "$")
    palabra = palabra.replace("t", "7")
    palabra = palabra.replace("T", "7")
    return palabra

def generar_contraseña():
    palabra = entrada_palabra.get()
    
    if palabra == "":
        messagebox.showwarning("Error", "Ingrese una palabra o nombre.")
        return

    try:
        longitud = int(entrada_longitud.get())
    except:
        messagebox.showwarning("Error", "Ingrese una longitud válida.")
        return

    if longitud < len(palabra):
        messagebox.showwarning("Error", "La longitud debe ser igual o mayor que la palabra ingresada.")
        return

    caracteres = ""
    tipos = 0

    if var_mayusculas.get() == 1:
        caracteres += string.ascii_uppercase
        tipos += 1

    if var_minusculas.get() == 1:
        caracteres += string.ascii_lowercase
        tipos += 1

    if var_numeros.get() == 1:
        caracteres += string.digits
        tipos += 1

    if var_simbolos.get() == 1:
        caracteres += "".join(simbolos_disponibles)
        tipos += 1

    if caracteres == "":
        messagebox.showwarning("Error", "Debe seleccionar al menos un tipo de carácter.")
        return

    contraseña = personalizar(palabra)

    while len(contraseña) < longitud:
        contraseña += random.choice(caracteres)

    historial.append(contraseña)

    if longitud >= 12 and tipos == 4:
        nivel = "FUERTE"
    elif longitud >= 8 and tipos >= 3:
        nivel = "MEDIA"
    else:
        nivel = "DÉBIL"

    etiqueta_resultado.config(text="Contraseña generada: " + contraseña)
    etiqueta_nivel.config(text="Nivel de seguridad: " + nivel)

    lista_historial.insert(tk.END, contraseña)

def limpiar():
    entrada_palabra.delete(0, tk.END)
    entrada_longitud.delete(0, tk.END)
    etiqueta_resultado.config(text="Contraseña generada:")
    etiqueta_nivel.config(text="Nivel de seguridad:")

historial = []
simbolos_disponibles = ("!", "@", "#", "$", "%", "&", "*", "?")

ventana = tk.Tk()
ventana.title("Generador Seguro de Contraseñas")
ventana.geometry("500x520")

titulo = tk.Label(ventana, text="GENERADOR SEGURO DE CONTRASEÑAS", font=("Arial", 14, "bold"))
titulo.pack(pady=10)

tk.Label(ventana, text="Ingrese una palabra o nombre:").pack()
entrada_palabra = tk.Entry(ventana, width=35)
entrada_palabra.pack(pady=5)

tk.Label(ventana, text="Ingrese la longitud de la contraseña:").pack()
entrada_longitud = tk.Entry(ventana, width=35)
entrada_longitud.pack(pady=5)

var_mayusculas = tk.IntVar()
var_minusculas = tk.IntVar()
var_numeros = tk.IntVar()
var_simbolos = tk.IntVar()

tk.Checkbutton(ventana, text="Incluir mayúsculas", variable=var_mayusculas).pack()
tk.Checkbutton(ventana, text="Incluir minúsculas", variable=var_minusculas).pack()
tk.Checkbutton(ventana, text="Incluir números", variable=var_numeros).pack()
tk.Checkbutton(ventana, text="Incluir símbolos", variable=var_simbolos).pack()

boton_generar = tk.Button(ventana, text="Generar contraseña", command=generar_contraseña)
boton_generar.pack(pady=10)

boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
boton_limpiar.pack(pady=5)

etiqueta_resultado = tk.Label(ventana, text="Contraseña generada:", font=("Arial", 11, "bold"))
etiqueta_resultado.pack(pady=10)

etiqueta_nivel = tk.Label(ventana, text="Nivel de seguridad:", font=("Arial", 11))
etiqueta_nivel.pack(pady=5)

tk.Label(ventana, text="Historial de contraseñas:").pack(pady=5)

lista_historial = tk.Listbox(ventana, width=45, height=7)
lista_historial.pack()

ventana.mainloop()