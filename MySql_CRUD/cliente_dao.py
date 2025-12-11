# Data Access Object (DAO) para manejar operaciones de clientes en la base de datos
from conexion import Conexion
from cliente import Cliente

class ClienteDAO:
    def __init__(self):
        # Creamos una instancia de la conexión a la BD
        self.conexion = Conexion()
    
    # Método para crear un nuevo cliente
    def crear(self, cliente):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                # Consulta SQL para insertar cliente
                sql = "INSERT INTO clientes (nombre, email, telefono) VALUES (%s, %s, %s)"
                valores = (cliente.nombre, cliente.email, cliente.telefono)
                cursor.execute(sql, valores)
                conn.commit()
                # Asignamos el ID generado al objeto cliente
                cliente.id = cursor.lastrowid
                print(f" Cliente creado exitosamente con ID: {cliente.id}")
                return True
            except Exception as e:
                print(f" Error al crear cliente: {e}")
                return False
            finally:
                # Cerramos recursos
                cursor.close()
                conn.close()
        return False
    
    # Método para obtener todos los clientes
    def listar(self):
        conn = self.conexion.conectar()
        clientes = []
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM clientes")
                resultados = cursor.fetchall()
                # Convertimos cada fila en un objeto Cliente
                for fila in resultados:
                    cliente = Cliente(fila[1], fila[2], fila[3], fila[0])
                    clientes.append(cliente)
            except Exception as e:
                print(f" Error al listar clientes: {e}")
            finally:
                cursor.close()
                conn.close()
        return clientes
    
    # Método para buscar cliente por su ID
    def obtener_por_id(self, id):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM clientes WHERE id = %s", (id,))
                fila = cursor.fetchone()
                if fila:
                    # Creamos objeto Cliente con los datos obtenidos
                    return Cliente(fila[1], fila[2], fila[3], fila[0])
                else:
                    print(f"No se encontró cliente con ID: {id}")
            except Exception as e:
                print(f"Error al obtener cliente: {e}")
            finally:
                cursor.close()
                conn.close()
        return None
    
    # Método para actualizar datos de un cliente
    def actualizar(self, cliente):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                sql = "UPDATE clientes SET nombre=%s, email=%s, telefono=%s WHERE id=%s"
                valores = (cliente.nombre, cliente.email, cliente.telefono, cliente.id)
                cursor.execute(sql, valores)
                conn.commit()
                print(" Cliente actualizado exitosamente")
                return True
            except Exception as e:
                print(f" Error al actualizar cliente: {e}")
                return False
            finally:
                cursor.close()
                conn.close()
        return False
    
    # Método para eliminar un cliente
    def eliminar(self, id):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                # Verificamos si el cliente tiene pedidos
                cursor.execute("SELECT COUNT(*) FROM pedidos WHERE cliente_id = %s", (id,))
                num_pedidos = cursor.fetchone()[0]
                
                # Si tiene pedidos, pedimos confirmación
                if num_pedidos > 0:
                    confirmacion = input(f"Este cliente tiene {num_pedidos} pedido(s). ¿Eliminar de todas formas? (s/n): ")
                    if confirmacion.lower() != 's':
                        print("✗ Eliminación cancelada")
                        return False
                
                # Eliminamos el cliente
                cursor.execute("DELETE FROM clientes WHERE id = %s", (id,))
                conn.commit()
                print("Cliente eliminado exitosamente")
                return True
            except Exception as e:
                print(f"Error al eliminar cliente: {e}")
                return False
            finally:
                cursor.close()
                conn.close()
        return False