#importar el archivo de conexion
from Conexion import *

class CClientes:

    def mostrarClientes():
        try:
            con = CConexion.ConexionBaseDeDatos()   #creo una variable con la conexion a la bd
            cursor = con.cursor()                   #ejectura la conexion a la bd
            cursor.execute("select * from usuarios")   #consulta sql
            miResultado = cursor.fetchall()    #almacena el resultado de la consulta en una variable
            con.commit()        #inserta el registro

            con.close()

            return miResultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar los datos {}".format(error))

    def ingresarClientes(nombres, apellidos, sexo):
        try:
            con = CConexion.ConexionBaseDeDatos()   #creo una variable con la conexion a la bd
            cursor = con.cursor()                   #ejectura la conexion a la bd
            sql = "insert into usuarios values(null, %s, %s, %s);"
            #La variable valores tiene que ser un Tupla
            #Como minima expresion es: (valor,) la coma hace que sea una tupla
            #Las tuplas son listar INMUTABLES, osea que no se pueden MODIFICAR
            valores = (nombres, apellidos, sexo)
            cursor.execute(sql, valores)    #une la consulta con las variables q le pasé
            con.commit()        #inserta el registro

            print(cursor.rowcount, "Registro ingresado.")

            con.close()


        except mysql.connector.Error as error:
            print("Error de ingreso de datos {}".format(error))

    def modificarClientes(idUsuario, nombres, apellidos, sexo):
        try:
            con = CConexion.ConexionBaseDeDatos()   #creo una variable con la conexion a la bd
            cursor = con.cursor()                   #ejectura la conexion a la bd
            sql = "update usuarios set usuarios.nombres = %s, usuarios.apellidos = %s" \
                  ", usuarios.sexo = %s where usuarios.id = %s"
            #La variable valores tiene que ser un Tupla
            #Como minima expresion es: (valor,) la coma hace que sea una tupla
            #Las tuplas son listar INMUTABLES, osea que no se pueden MODIFICAR
            valores = (nombres, apellidos, sexo, idUsuario)
            cursor.execute(sql, valores)    #une la consulta con las variables q le pasé
            con.commit()        #inserta el registro

            print(cursor.rowcount, "Registro actualizado.")

            con.close()


        except mysql.connector.Error as error:
            print("Error de actualización de datos {}".format(error))
    
    def eliminarClientes(idUsuario):
        try:
            con = CConexion.ConexionBaseDeDatos()   #creo una variable con la conexion a la bd
            cursor = con.cursor()                   #ejectura la conexion a la bd
            sql = "delete from usuarios where usuarios.id = %s;"
            #La variable valores tiene que ser un Tupla
            #Como minima expresion es: (valor,) la coma hace que sea una tupla
            #Las tuplas son listar INMUTABLES, osea que no se pueden MODIFICAR

            valores = (idUsuario,)
            cursor.execute(sql, valores)    #une la consulta con las variables q le pasé
            con.commit()        #inserta el registro

            print(cursor.rowcount, "Registro eliminado.")
            con.close()

        except mysql.connector.Error as error:
            print("Error de eliminación de datos {}".format(error))
    ###PASAMOS A LA CLASE PythonMySql      (INTERFAZ)