class Producto:
    def __init__(self, nombre, categoria, precio, cantidad):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.cantidad = cantidad

    def actualizar_cantidad(self, cantidad): # Esto significa que se puede actualizar la cantidad del producto y se asigna el nuevo valor a la variable cantidad
        self.cantidad = cantidad

    def mostrar_informacion(self): # Este codigo muestra la información del producto y la devuelve en un formato legible 
        return f"Producto: {self.nombre}, Categoría: {self.categoria}, Precio: ${self.precio}, Cantidad: {self.cantidad}"