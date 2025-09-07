from ast import Delete
import tkinter as tk
from tkinter import messagebox
###Definicion de funciones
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
    ###Generar la cadena de caracteres
    datos = "Nombres: "+ nombres + "\n"+ "Apellidos: "+ apellidos + "\n"+ "Edad: "+ edad + "\n"+ "Estatura: "+ estatura + "\n"+ "Telefonos: "+ telefono + "\n"+ "Genero: "+ genero
    ###Guardar los archivos en el archivo txt
    with open("C:\\Users\\troy_\\Downloads\\3O2025Datos.txt", "a") as archivo:
        archivo.write(datos + "\n\n")
    ###Mostrar mensaje de confirmacion
    messagebox.showinfo("Informacion", "Datos guardados con exito: \n\n"+datos)
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)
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
