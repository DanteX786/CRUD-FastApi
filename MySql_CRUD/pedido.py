# Clase que representa un Pedido en el sistema
class Pedido:
    # Variable de clase para auto-incrementar IDs
    _contador_id = 1
    
    def __init__(self, cliente_id=None, fecha_pedido=None, producto="", 
                 cantidad=0, estado="pendiente", id=None):
        # Lógica para asignar ID automáticamente
        if id is None:
            # Si no se proporciona ID, usa el contador
            self.id = Pedido._contador_id
            Pedido._contador_id += 1
        else:
            # Si se proporciona ID, lo usa y actualiza contador
            self.id = id
            if id >= Pedido._contador_id:
                Pedido._contador_id = id + 1
        
        # Atributos del pedido
        self.cliente_id = cliente_id  # ID del cliente que hizo el pedido
        self.fecha_pedido = fecha_pedido  # Fecha del pedido
        self.producto = producto  # Nombre del producto
        self.cantidad = cantidad  # Cantidad solicitada
        self.estado = estado  # Estado del pedido (pendiente por defecto)
        self.cliente_nombre = None  # Nombre del cliente (se llena después)
    
    # Método para mostrar el pedido como cadena
    def __str__(self):
        # Incluye nombre del cliente si está disponible
        cliente_info = f" ({self.cliente_nombre})" if self.cliente_nombre else ""
        return f"Pedido {self.id}: {self.producto}{cliente_info} - {self.estado}"