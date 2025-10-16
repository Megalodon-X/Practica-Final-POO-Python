class Cliente:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.historial_compras = [] # Esto es para guardar el historial de compras del cliente

    def actualizar_informacion(self, direccion=None, telefono=None): # Esto es para actualizar la informacion del cliente
        if direccion:
            self.direccion = direccion
        if telefono:
            self.telefono 

    def registrar_compra(self, compra): # Esto es para registrar una compra en el historial
        self.historial_compras.append(compra)

    def mostrar_informacion(self): # Esto es para mostrar la informacion del cliente
        return f"Cliente: {self.nombre}, Dirección: {self.direccion}, Teléfono: {self.telefono}"
    