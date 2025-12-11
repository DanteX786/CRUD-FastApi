# API REST para gestión de pedidos con FastAPI
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from database import db  # Importamos nuestra clase de base de datos

app = FastAPI()

# Modelo de datos para Cliente
class Cliente(BaseModel):
    nombre: str
    email: str
    telefono: str

# Modelo de datos para Pedido
class Pedido(BaseModel):
    cliente_id: int
    fecha_pedido: Optional[str] = None
    producto: str
    cantidad: int
    estado: str = "pendiente"

# Ruta principal de la API
@app.get("/")
def read_index():
    return {"message": "API de Gestión de Pedidos - MySQL"}

# ==================== ENDPOINTS PARA CLIENTES ====================

# Obtener todos los clientes
@app.get("/clientes/")
def listar_clientes():
    query = "SELECT * FROM clientes"
    clientes = db.ejecutar_query(query)
    if clientes is None:
        raise HTTPException(status_code=500, detail="Error al consultar BD")
    return {"data": clientes}

# Obtener un cliente por ID
@app.get("/clientes/{id}")
def mostrar_cliente(id: int):
    query = "SELECT * FROM clientes WHERE id = %s"
    resultado = db.ejecutar_query(query, (id,))
    if not resultado:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return {"data": resultado[0]}

# Crear nuevo cliente
@app.post("/clientes/")
def crear_cliente(cliente: Cliente):
    query = "INSERT INTO clientes (nombre, email, telefono) VALUES (%s, %s, %s)"
    cliente_id = db.ejecutar_insert_update(query, (cliente.nombre, cliente.email, cliente.telefono))
    if cliente_id:
        return {
            "message": f"Cliente '{cliente.nombre}' creado exitosamente",
            "data": {"id": cliente_id, **cliente.dict()}
        }
    raise HTTPException(status_code=500, detail="Error al crear cliente")

# Actualizar cliente existente
@app.put("/clientes/{id}")
def actualizar_cliente(id: int, cliente: Cliente):
    verificar = db.ejecutar_query("SELECT * FROM clientes WHERE id = %s", (id,))
    if not verificar:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    query = "UPDATE clientes SET nombre=%s, email=%s, telefono=%s WHERE id=%s"
    db.ejecutar_insert_update(query, (cliente.nombre, cliente.email, cliente.telefono, id))
    
    return {"message": f"Cliente '{cliente.nombre}' actualizado", "data": {"id": id, **cliente.dict()}}

# Eliminar cliente
@app.delete("/clientes/{id}")
def eliminar_cliente(id: int):
    verificar = db.ejecutar_query("SELECT * FROM clientes WHERE id = %s", (id,))
    if not verificar:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    nombre = verificar[0]['nombre']
    db.ejecutar_insert_update("DELETE FROM clientes WHERE id = %s", (id,))
    return {"message": f"Cliente '{nombre}' eliminado", "id": id}

# ==================== ENDPOINTS PARA PEDIDOS ====================

# Obtener todos los pedidos
@app.get("/pedidos/")
def listar_pedidos():
    query = """
        SELECT p.id, p.cliente_id, p.fecha_pedido, p.producto, 
               p.cantidad, p.estado, c.nombre as cliente_nombre
        FROM pedidos p INNER JOIN clientes c ON p.cliente_id = c.id
    """
    pedidos = db.ejecutar_query(query)
    if pedidos is None:
        raise HTTPException(status_code=500, detail="Error al consultar BD")
    return {"data": pedidos}

# Obtener un pedido por ID
@app.get("/pedidos/{id}")
def mostrar_pedido(id: int):
    query = """
        SELECT p.id, p.cliente_id, p.fecha_pedido, p.producto, 
               p.cantidad, p.estado, c.nombre as cliente_nombre
        FROM pedidos p INNER JOIN clientes c ON p.cliente_id = c.id
        WHERE p.id = %s
    """
    resultado = db.ejecutar_query(query, (id,))
    if not resultado:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return {"data": resultado[0]}

# Crear nuevo pedido
@app.post("/pedidos/")
def crear_pedido(pedido: Pedido):
    cliente = db.ejecutar_query("SELECT id FROM clientes WHERE id = %s", (pedido.cliente_id,))
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    if not pedido.fecha_pedido:
        from datetime import date
        pedido.fecha_pedido = str(date.today())
    
    query = "INSERT INTO pedidos (cliente_id, fecha_pedido, producto, cantidad, estado) VALUES (%s, %s, %s, %s, %s)"
    pedido_id = db.ejecutar_insert_update(query, (pedido.cliente_id, pedido.fecha_pedido, pedido.producto, pedido.cantidad, pedido.estado))
    
    if pedido_id:
        return {"message": f"Pedido de '{pedido.producto}' creado", "data": {"id": pedido_id, **pedido.dict()}}
    raise HTTPException(status_code=500, detail="Error al crear pedido")

# Actualizar pedido existente
@app.put("/pedidos/{id}")
def actualizar_pedido(id: int, pedido: Pedido):
    verificar = db.ejecutar_query("SELECT * FROM pedidos WHERE id = %s", (id,))
    if not verificar:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    query = "UPDATE pedidos SET cliente_id=%s, fecha_pedido=%s, producto=%s, cantidad=%s, estado=%s WHERE id=%s"
    db.ejecutar_insert_update(query, (pedido.cliente_id, pedido.fecha_pedido, pedido.producto, pedido.cantidad, pedido.estado, id))
    
    return {"message": f"Pedido de '{pedido.producto}' actualizado", "data": {"id": id, **pedido.dict()}}

# Eliminar pedido
@app.delete("/pedidos/{id}")
def eliminar_pedido(id: int):
    verificar = db.ejecutar_query("SELECT * FROM pedidos WHERE id = %s", (id,))
    if not verificar:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    producto = verificar[0]['producto']
    db.ejecutar_insert_update("DELETE FROM pedidos WHERE id = %s", (id,))
    return {"message": f"Pedido de '{producto}' eliminado", "id": id}

# Obtener pedidos de un cliente específico
@app.get("/clientes/{id}/pedidos")
def listar_pedidos_cliente(id: int):
    cliente = db.ejecutar_query("SELECT * FROM clientes WHERE id = %s", (id,))
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    query = "SELECT * FROM pedidos WHERE cliente_id = %s"
    pedidos = db.ejecutar_query(query, (id,))
    
    return {"cliente": cliente[0]['nombre'], "total_pedidos": len(pedidos), "data": pedidos}