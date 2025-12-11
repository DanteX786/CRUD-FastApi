# Clase para manejar la conexión a la base de datos MySQL
import mysql.connector
from mysql.connector import Error

class Conexion:
    # Constructor con configuración de la BD
    def __init__(self):
        self.host = 'localhost'       
        self.database = 'pedidos_db'  
        self.user = 'root'            
        self.password = ''             
    
    # Método para establecer conexión
    def conectar(self):
        try:
            # Intenta conectar con los parámetros configurados
            conexion = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            # Verifica si la conexión fue exitosa
            if conexion.is_connected():
                return conexion  # Retorna el objeto de conexión
        except Error as e:
            # Si hay error, muestra mensaje
            print(f"Error al conectar a MySQL: {e}")
            return None  # Retorna None si falla