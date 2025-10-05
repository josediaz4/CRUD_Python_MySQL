import tkinter as tk

#Importar los modulos restantes de Tkinter
from tkinter import *  #Importa todos los modulos
from tkinter import ttk
from tkinter import messagebox  #cuadros de mensajes pop

#Importar la clase Conexion y Clientes
from Clientes import *
from Conexion import *

class FormularioClientes:

    #Crear variables globales, xq hay que reutilizarlas
    global base
    base = None

    global groupBoxForm
    groupBoxForm = None

    global groupBoxRegistros
    groupBoxRegistros = None

    global textBoxId
    textBoxId = None

    global textBoxNombres
    textBoxNombres = None

    global textBoxApellidos
    textBoxApellidos = None

    global combo
    combo = None

    

    global tree
    tree = None


def Formulario():
        global base
        global groupBoxForm
        global groupBoxRegistros
        global textBoxId
        global textBoxNombres
        global textBoxApellidos
        global combo
        global tree

        try:
            base = Tk()
            base.geometry("1200x300")
            base.title("Formulario Python")

            #Formulario campos (izquierda)
            groupBoxForm = LabelFrame(base, text="Datos del Personal", padx=5, pady=5)     #Panel que almacena mas controles
            groupBoxForm.grid(row=0, column=0, padx=10, pady=10)

            labelId = Label(groupBoxForm, text="Id: ", width=13, font=("arial",12)).grid(row=0, column=0)
            textBoxId = Entry(groupBoxForm)
            textBoxId.grid(row=0, column=1)

            labelNombres = Label(groupBoxForm, text="Nombres: ", width=13, font=("arial",12)).grid(row=1, column=0)
            textBoxNombres = Entry(groupBoxForm)
            textBoxNombres.grid(row=1, column=1)

            labelApellidos = Label(groupBoxForm, text="Apellidos: ", width=13, font=("arial",12)).grid(row=2, column=0)
            textBoxApellidos = Entry(groupBoxForm)
            textBoxApellidos.grid(row=2, column=1)

            labelSexo = Label(groupBoxForm, text="Sexo: ", width=13, font=("arial",12)).grid(row=3, column=0)
            seleccionSexo = tk.StringVar()
            seleccionSexo.set("Masculino")
            combo = ttk.Combobox(groupBoxForm, values=["Masculino","Femenino"], textvariable=seleccionSexo)
            combo.grid(row=3, column=1)

            botonGuardar = Button(groupBoxForm, text="Guardar", width=10, command= guardarRegistros).grid(row=4, column=0)
            botonModificar = Button(groupBoxForm, text="Modificar", width=10, command= modificarRegistro).grid(row=4, column=1)
            botonEliminar = Button(groupBoxForm, text="Eliminar", width=10, command=eliminarRegistro).grid(row=4, column=2)

            #Grilla con registros
            groupBoxRegistros = LabelFrame(base, text="Lista del Personal", padx=5, pady=5,)
            groupBoxRegistros.grid(row=0, column=1, padx=5, pady=5)

            #crear un TreeView
            #Configurar las columnas
            tree = ttk.Treeview(groupBoxRegistros,columns=("Id","Nombres","Apellidos","Sexo"), show=("headings"), height=5,)
            tree.column("#1", anchor= CENTER)
            tree.heading("#1", text="Id")
            tree.column("#2", anchor= CENTER)
            tree.heading("#2", text="Nombres")
            tree.column("#3", anchor= CENTER)
            tree.heading("#3", text="Apellidos")
            tree.column("#4", anchor= CENTER)
            tree.heading("#4", text="Sexo")

            #Agregar los datos a la tabla
            #mostrar los datos
            for row in CClientes.mostrarClientes():
                 tree.insert("", END, values=row)

            #Ejecutar la funcion de hacer click y rellenar los Entry
            tree.bind("<<TreeviewSelect>>", seleccionarRegistro)


            tree.pack()  #para mostrar lo que hacemos, sino no muestra nada


            base.mainloop()  #variable para que se pueda cerrar
                             #siempre va al ultimo
        except ValueError as error:
            print("Error al mostrar la interfaz, error: {}".format(error))

    #funcion para guardar los registros
def guardarRegistros():
        global textBoxNombres, textBoxApellidos, combo, groupBoxForm

        try:
            #Verificar si los widget(botones y cajas) estan inicializados
            if textBoxNombres is None or textBoxApellidos is None or combo is None:
                print("Los widgets no estan inicializados")
                return
            
            #si estan inicializados, guardar los valores
            nombres = textBoxNombres.get()
            apellidos = textBoxApellidos.get()
            sexo = combo.get()

            #entonces llamo a la funcion de ingresarClietnes, de la clase Clientes
            CClientes.ingresarClientes(nombres, apellidos, sexo)
            messagebox.showinfo("Información","Los datos fueron guardados.")

            #Actualizar o refrescar la grilla
            actualizarTreeView()

            #limpiar los campos
            textBoxNombres.delete(0, END)
            textBoxApellidos.delete(0, END)

        except ValueError as error:
            print("Error al ingresar los datos {}".format(error))

#funcion para actualizar los registros de la grilla sin tener que cerrar el progr
def actualizarTreeView():
     global tree

     try:
          #Borrar todos los elementos actuales del TreeView
          tree.delete(*tree.get_children())

          #Obtener los nuevos datos que deseamos mostrar
          datos = CClientes.mostrarClientes()

          #Insertamoslos nuevos datos en el TreeView
          for row in CClientes.mostrarClientes():
               tree.insert("", END, values = row)
     except ValueError as error:
        print("Error al actualizar tabla {}".format(error))

#Funcion para seleccionar un elemento de la grilla
def seleccionarRegistro(event):
     try:
          itemSeleccionado = tree.focus()

          if itemSeleccionado:
               #Obtener los valores por columnas
               valores = tree.item(itemSeleccionado)['values']

               #Establecer los valores en los widgets Entry
               textBoxId.delete(0, END)
               textBoxId.insert(0, valores[0])
               textBoxNombres.delete(0, END)
               textBoxNombres.insert(0, valores[1])
               textBoxApellidos.delete(0, END)
               textBoxApellidos.insert(0, valores[2])
               combo.set(valores[3])
     except ValueError as error:
          print("No se pudo seleccionar el registro {}".format(error))

#Funcion para modificar un registro
def modificarRegistro():
        global textBoxId, textBoxNombres, textBoxApellidos, combo, groupBoxForm

        try:
            #Verificar si los widget(botones y cajas) estan inicializados
            if textBoxId is None or textBoxNombres is None or textBoxApellidos is None or combo is None:
                print("Los widgets no estan inicializados")
                return
            
            #si estan inicializados, guardar los valores
            idUsuario = textBoxId.get()
            nombres = textBoxNombres.get()
            apellidos = textBoxApellidos.get()
            sexo = combo.get()

            #entonces llamo a la funcion de modificarClientes, de la clase Clientes
            CClientes.modificarClientes(idUsuario, nombres, apellidos, sexo)
            messagebox.showinfo("Información","Los datos fueron actualizados.")

            #Actualizar o refrescar la grilla
            actualizarTreeView()

            #limpiar los campos
            textBoxId.delete(0, END)
            textBoxNombres.delete(0, END)
            textBoxApellidos.delete(0, END)

        except ValueError as error:
            print("Error al ingresar los datos {}".format(error))

#Funcion para eliminar un registro
def eliminarRegistro():
        global textBoxId, textBoxNombres, textBoxApellidos

        try:
            #Verificar si los widget(botones y cajas) estan inicializados
            if textBoxId is None:
                print("Los widgets no estan inicializados")
                return
            
            #si estan inicializados, guardar los valores
            idUsuario = textBoxId.get()

            #entonces llamo a la funcion de eliminarClientes, de la clase Clientes
            CClientes.eliminarClientes(idUsuario)
            messagebox.showinfo("Información","El cliente fue eliminado correctamente.")

            #Actualizar o refrescar la grilla
            actualizarTreeView()

            #limpiar los campos
            textBoxId.delete(0, END)
            textBoxNombres.delete(0, END)
            textBoxApellidos.delete(0, END)

        except ValueError as error:
            print("Error al eliminar los datos {}".format(error))
Formulario()