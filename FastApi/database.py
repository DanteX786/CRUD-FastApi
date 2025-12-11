# Clase para manejar la conexión con la base de datos MySQL
import mysql.connector
from mysql.connector import Error

class Database:
    # Constructor con configuración básica
    def __init__(self):
        self.host = 'localhost'
        self.database = 'pedidos_db'
        self.user = 'root'
        self.password = ''
        
    # Método para establecer conexión con la BD
    def conectar(self):
        try:
            conexion = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            if conexion.is_connected():
                return conexion
        except Error as e:
            print(f"Error al conectar a MySQL: {e}")
            return None
    
    # Ejecuta consultas SELECT (devuelven datos)
    def ejecutar_query(self, query, params=None):
        conexion = self.conectar()
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                cursor.execute(query, params or ())
                resultados = cursor.fetchall()
                cursor.close()
                conexion.close()
                return resultados
            except Error as e:
                print(f"Error: {e}")
                return None
        return None
    
    # Ejecuta INSERT, UPDATE, DELETE (modifican datos)
    def ejecutar_insert_update(self, query, params=None):
        conexion = self.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(query, params or ())
                conexion.commit()  # Confirmar cambios
                last_id = cursor.lastrowid  # ID del último registro insertado
                cursor.close()
                conexion.close()
                return last_id
            except Error as e:
                print(f"Error: {e}")
                return None
        return None

# Instancia global para usar en toda la aplicación
db = Database()