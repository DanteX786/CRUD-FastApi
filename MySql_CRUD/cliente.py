# Clase que representa a un Cliente en el sistema
class Cliente:
    # Variable de clase para auto-incrementar IDs
    _contador_id = 1
    
    def __init__(self, nombre="", email="", telefono="", id=None):
        # Lógica para asignar ID automáticamente
        if id is None:
            # Si no se proporciona ID, usamos el contador automático
            self.id = Cliente._contador_id
            Cliente._contador_id += 1
        else:
            # Si se proporciona ID, lo usamos y actualizamos el contador
            self.id = id
            if id >= Cliente._contador_id:
                Cliente._contador_id = id + 1
        
        # Atributos del cliente
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
    
    # Método para representar el cliente como cadena
    def __str__(self):
        return f"Cliente {self.id}: {self.nombre} - {self.email}"