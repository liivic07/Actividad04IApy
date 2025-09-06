
## 30LIDS-LidiaVicente-03Python-MEJORADO SIMPLE
## Formulario de registro almacenamiento en TXT con validaciones básicas
import tkinter as tk
from tkinter import messagebox
import re

### Definicion de funciones
def limpiar_campo():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campo()

def validar_datos(nombres, apellidos, edad, estatura, telefono, genero):
    errores = []
    
    # Validar que no estén vacíos los campos obligatorios
    if not nombres.strip():
        errores.append("El nombre no puede estar vacío")
    
    if not apellidos.strip():
        errores.append("Los apellidos no pueden estar vacíos")
    
    if not edad.strip():
        errores.append("La edad no puede estar vacía")
    
    if not estatura.strip():
        errores.append("La estatura no puede estar vacía")
    
    if not telefono.strip():
        errores.append("El teléfono no puede estar vacío")
    
    if genero == 0:
        errores.append("Debe seleccionar un género")
    
    # Validar que la edad sea un número
    if edad.strip():
        try:
            edad_num = int(edad)
            if edad_num <= 0 or edad_num > 120:
                errores.append("La edad debe ser un número entre 1 y 120")
        except ValueError:
            errores.append("La edad debe ser un número válido")
    
    # Validar que la estatura sea un número
    if estatura.strip():
        try:
            estatura_num = float(estatura)
            if estatura_num <= 0 or estatura_num > 3:
                errores.append("La estatura debe ser un número entre 0.1 y 3 metros")
        except ValueError:
            errores.append("La estatura debe ser un número válido")
    
    # Validar que el teléfono solo contenga números
    if telefono.strip() and not telefono.isdigit():
        errores.append("El teléfono debe contener solo números")
    
    # Validar longitud del teléfono
    if telefono.strip() and len(telefono) < 10:
        errores.append("El teléfono debe tener al menos 10 dígitos")
    
    return errores

def guardar_valores():
    # Obtener valores desde los entrys
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()
    
    # Validar los datos
    errores = validar_datos(nombres, apellidos, edad, estatura, telefono, var_genero.get())
    
    # Si hay errores, mostrarlos y no guardar
    if errores:
        mensaje_error = "Se encontraron los siguientes errores:\n\n" + "\n".join(f"• {error}" for error in errores)
        messagebox.showerror("Error de validación", mensaje_error)
        return
    
    # Obtener el genero de los RadioButtons
    genero = ""
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    
    # Generar la cadena de caracteres
    datos = "Nombres: " + nombres + "\n" \
            + "Apellidos: " + apellidos + "\n" \
            + "Edad: " + edad + " años\n" \
            + "Estatura: " + estatura + " metros\n" \
            + "Telefono: " + telefono + "\n" \
            + "Genero: " + genero + "\n" \
            + "-" * 40
    
    # Guardar los datos en el archivo TXT
    try:
        with open("302024Datos.txt", "a") as archivo:
            archivo.write(datos + "\n\n")
        
        # Mostrar mensaje de confirmacion
        messagebox.showinfo("Información", "Datos guardados con éxito:\n\n" + datos)
        
        # Limpiar campos
        limpiar_campo()
        
    except Exception as e:
        messagebox.showerror("Error", "No se pudieron guardar los datos: " + str(e))

### Creacion de Ventana
ventana = tk.Tk()
ventana.geometry("520x620")
ventana.title("Formulario con Validaciones")

# Crear variable para el RadioButton
var_genero = tk.IntVar()

# Creacion de etiquetas y campos de entrada
lbNombre = tk.Label(ventana, text="Nombres :")
lbNombre.pack()
tbNombre = tk.Entry(ventana)
tbNombre.pack()

lbApellidos = tk.Label(ventana, text="Apellidos :")
lbApellidos.pack()
tbApellidos = tk.Entry(ventana)
tbApellidos.pack()

lbTelefono = tk.Label(ventana, text="Telefono :")
lbTelefono.pack()
tbTelefono = tk.Entry(ventana)
tbTelefono.pack()

lbEdad = tk.Label(ventana, text="Edad :")
lbEdad.pack()
tbEdad = tk.Entry(ventana)
tbEdad.pack()

lbEstatura = tk.Label(ventana, text="Estatura (metros):")
lbEstatura.pack()
tbEstatura = tk.Entry(ventana)
tbEstatura.pack()

lbGenero = tk.Label(ventana, text="Genero")
lbGenero.pack()
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rbMujer.pack()

### Creacion de Botones
btnBorrar = tk.Button(ventana, text="Borrar valores", command=borrar_fun)
btnBorrar.pack()

btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores)
btnGuardar.pack()

### Ejecucion de ventana
ventana.mainloop()