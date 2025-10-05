#Primero antes que nada, en la consola escribir: pip install mysql-connector-python

#importar la libreria 
import mysql.connector

class CConexion:
    def ConexionBaseDeDatos():
        try:
            conexion = mysql.connector.connect(user='root',
                                           password='M@nudiaz1',
                                           host='127.0.0.1',
                                           database='clientesdb',
                                           port='3306')
        
            print("¡Conexion Correcta!")
            return conexion
    
        except mysql.connector.Error as error:  
            print("Error al conectar a la base de datos {}".format(error))
            return conexion
        
    ConexionBaseDeDatos()