import tkinter as tk
from tkinter import messagebox
import mysql.connector
import re
###Definicion de funciones
def insertarRegistro(nombre, apellidos, telefono, estatura, edad, genero):
    try:
        conexion = mysql.connector.Connect(
            host="localhost",
            user="root",
            password="",
            database="formulario3oo",
            port="3306"
            )

        cursor = conexion.cursor()
        stringQuery= "INSERT INTO registro (nombre, apellidos, telefono, estatura, edad, genero) VALUES (%s, %s, %s, %s, %s, %s)"
        valores = nombre, apellidos, telefono, estatura, edad, genero
        cursor.execute(stringQuery, valores)
        conexion.commit()
        cursor.close()
        conexion.close()
        messagebox.showinfo("Insercion correcta", "Datos insertados correctamente en la base de datos.")
    except mysql.connector.Error as err:
        messagebox.showerror("Error en la base de datos", f"Error al insertar datos: {err}")
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)
def borrar_fun():
    limpiar_campos()
def guardar_valores():
    #Obtener valores deesde los entrys
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()
    ### Obtener el genero de los radio buttons
    genero = ""
    if var_genero.get()==1:
        genero = "Hombre"
    elif var_genero.get()==2:
        genero = "Mujer"
    # Validar que los campos tengan el formato correcto 
    if (es_entero_valido(edad) and es_decimal_valido(estatura) and es_entero_valido_de_10_digitos(telefono) and 
        es_texto_valido(nombres) and es_texto_valido(apellidos)):
        datos = ("Nombres: " + nombres + "\n" + "Apellidos: " + apellidos + "\n" + "Edad: " + edad + " anos\n" 
            + "Estatura: " + estatura + "\n" + "Telefono: " + telefono + "\n" + "Genero: " + genero)

        with open ("3O2025.txt","a") as archivo:
            archivo.write(datos + "\n\n")
            insertarRegistro(nombres, apellidos, telefono, estatura, edad, genero)

        messagebox.showinfo("Informacion", "Datos guardados con exito: \n\n" + datos)

        borrar_fun()

    else:
        messagebox.showerror("Error", "Por favor, ingrese datos validos en los campos.")
def es_entero_valido(valor):
    try:
        int(valor)
        return True
    except ValueError:
        messagebox.showerror("Error edad", "Por favor, ingrese un numero entero valido en el campo de edad.")
        return False

def es_decimal_valido(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def es_entero_valido_de_10_digitos(valor):
    return valor.isdigit() and len(valor) == 10

def es_texto_valido(valor):
    return bool(re.match("^[a-zA-Z\\s]+$", valor))
###Creacion de la ventana principal
ventana = tk.Tk()
ventana.geometry("400x400")
ventana.title("Formulario Vr.01")
###Crear variable para el radio buttons
var_genero = tk.IntVar()
###Creacion de etiquetas y entrys
lbNombre = tk.Label(ventana, text="Nombres :")
lbNombre.pack()
tbNombre = tk.Entry()
tbNombre.pack()
lblApellidos = tk.Label(ventana, text="Apellidos :")
lblApellidos.pack()
tbApellidos = tk.Entry()
tbApellidos.pack()
lblTelefono = tk.Label(ventana, text="Telefono :")
lblTelefono.pack()
tbTelefono = tk.Entry()
tbTelefono.pack()
lblEdad = tk.Label(ventana, text="Edad :")
lblEdad.pack()
tbEdad = tk.Entry()
tbEdad.pack()
lblEstatura = tk.Label(ventana, text="Estatura :")
lblEstatura.pack()
tbEstatura = tk.Entry()
tbEstatura.pack()
lblGenero = tk.Label(ventana, text="Genero :")
lblGenero.pack()
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rbMujer.pack()
###Creacion de botones
btnBorrar = tk.Button(ventana, text="Borrar Valores", command=borrar_fun)
btnBorrar.pack()
btnGuardar = tk.Button(ventana, text="Guardar Valores", command=guardar_valores)
btnGuardar.pack()
###Ejecutar la ventana principal
ventana.mainloop()
