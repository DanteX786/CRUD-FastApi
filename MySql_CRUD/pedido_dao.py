# Data Access Object (DAO) para manejar operaciones de pedidos en la BD
from conexion import Conexion
from pedido import Pedido

class PedidoDAO:
    def __init__(self):
        # Instancia para manejar la conexión a la base de datos
        self.conexion = Conexion()
    
    # Método para crear un nuevo pedido
    def crear(self, pedido):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                # Verifica si existe el cliente antes de crear el pedido
                cursor.execute("SELECT id FROM clientes WHERE id = %s", (pedido.cliente_id,))
                if not cursor.fetchone():
                    print(f"✗ Error: No existe cliente con ID {pedido.cliente_id}")
                    return False
                
                # Inserta el nuevo pedido en la tabla
                sql = "INSERT INTO pedidos (cliente_id, fecha_pedido, producto, cantidad, estado) VALUES (%s, %s, %s, %s, %s)"
                valores = (pedido.cliente_id, pedido.fecha_pedido, pedido.producto, pedido.cantidad, pedido.estado)
                cursor.execute(sql, valores)
                conn.commit()
                pedido.id = cursor.lastrowid  # Asigna el ID generado
                print(f"✓ Pedido creado exitosamente con ID: {pedido.id}")
                return True
            except Exception as e:
                print(f"✗ Error al crear pedido: {e}")
                return False
            finally:
                cursor.close()
                conn.close()
        return False
    
    # Método para obtener todos los pedidos
    def listar(self):
        conn = self.conexion.conectar()
        pedidos = []
        if conn:
            try:
                cursor = conn.cursor()
                # Consulta que incluye el nombre del cliente (JOIN)
                sql = """SELECT p.id, p.cliente_id, p.fecha_pedido, p.producto, 
                         p.cantidad, p.estado, c.nombre
                         FROM pedidos p
                         INNER JOIN clientes c ON p.cliente_id = c.id"""
                cursor.execute(sql)
                resultados = cursor.fetchall()
                # Convierte cada resultado en un objeto Pedido
                for fila in resultados:
                    pedido = Pedido(fila[1], fila[2], fila[3], fila[4], fila[5], fila[0])
                    pedido.cliente_nombre = fila[6]  # Agrega el nombre del cliente
                    pedidos.append(pedido)
            except Exception as e:
                print(f"✗ Error al listar pedidos: {e}")
            finally:
                cursor.close()
                conn.close()
        return pedidos
    
    # Método para buscar un pedido por su ID
    def obtener_por_id(self, id):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                # Consulta que incluye el nombre del cliente
                sql = """SELECT p.id, p.cliente_id, p.fecha_pedido, p.producto, 
                         p.cantidad, p.estado, c.nombre
                         FROM pedidos p
                         INNER JOIN clientes c ON p.cliente_id = c.id
                         WHERE p.id = %s"""
                cursor.execute(sql, (id,))
                fila = cursor.fetchone()
                if fila:
                    # Crea objeto Pedido con los datos obtenidos
                    pedido = Pedido(fila[1], fila[2], fila[3], fila[4], fila[5], fila[0])
                    pedido.cliente_nombre = fila[6]
                    return pedido
                else:
                    print(f"✗ No se encontró pedido con ID: {id}")
            except Exception as e:
                print(f"✗ Error al obtener pedido: {e}")
            finally:
                cursor.close()
                conn.close()
        return None
    
    # Método para obtener pedidos de un cliente específico
    def listar_por_cliente(self, cliente_id):
        conn = self.conexion.conectar()
        pedidos = []
        if conn:
            try:
                cursor = conn.cursor()
                sql = """SELECT p.id, p.cliente_id, p.fecha_pedido, p.producto, 
                         p.cantidad, p.estado, c.nombre
                         FROM pedidos p
                         INNER JOIN clientes c ON p.cliente_id = c.id
                         WHERE p.cliente_id = %s"""
                cursor.execute(sql, (cliente_id,))
                resultados = cursor.fetchall()
                # Convierte resultados en objetos Pedido
                for fila in resultados:
                    pedido = Pedido(fila[1], fila[2], fila[3], fila[4], fila[5], fila[0])
                    pedido.cliente_nombre = fila[6]
                    pedidos.append(pedido)
            except Exception as e:
                print(f"✗ Error al listar pedidos del cliente: {e}")
            finally:
                cursor.close()
                conn.close()
        return pedidos
    
    # Método para actualizar un pedido existente
    def actualizar(self, pedido):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                sql = "UPDATE pedidos SET cliente_id=%s, fecha_pedido=%s, producto=%s, cantidad=%s, estado=%s WHERE id=%s"
                valores = (pedido.cliente_id, pedido.fecha_pedido, pedido.producto, pedido.cantidad, pedido.estado, pedido.id)
                cursor.execute(sql, valores)
                conn.commit()
                print("✓ Pedido actualizado exitosamente")
                return True
            except Exception as e:
                print(f"✗ Error al actualizar pedido: {e}")
                return False
            finally:
                cursor.close()
                conn.close()
        return False
    
    # Método para eliminar un pedido
    def eliminar(self, id):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM pedidos WHERE id = %s", (id,))
                conn.commit()
                print("✓ Pedido eliminado exitosamente")
                return True
            except Exception as e:
                print(f"✗ Error al eliminar pedido: {e}")
                return False
            finally:
                cursor.close()
                conn.close()
        return False