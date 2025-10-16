from datetime import datetime


class Venta:
    def __init__(self, cliente, lista_de_productos):
        self.cliente = cliente
        self.lista_de_productos = lista_de_productos # Lista de objetos Producto
        self.fecha = datetime.now() # datetime sirve para obtener la fecha y hora actual
        self.total = self.calcular_total() # Calcula el total de la venta con el método calcular_total

    def calcular_total(self):
        return sum(producto.precio for producto in self.lista_de_productos) # Suma los precios de todos los productos en la lista que me van a estar pasando
    
    def registrar_venta(self): # Cada vez que se registre una venta, se agrega al historial del cliente
        self.cliente.registrar_compra(self)
        return f"Venta registrada: {self.mostrar_informacion()}"
        
    def mostrar_informacion(self):
        productos = ", ".join([producto.nombre for producto in self.lista_de_productos]) # Aca estoy poniendo que me muestre los nombres de la lista de productos
        return f"Cliente: {self.cliente.nombre}, Productos: [{productos}], Total: ${self.total}"