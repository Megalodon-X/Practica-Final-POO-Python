class Inventario:
    def __init__(self):
        self.lista_de_productos = []

    def agregar_producto(self, producto):
        self.lista_de_productos.append(producto) # Esto agrega un producto a la lista

    def actualizar_inventario(self, producto, cantidad):
        for prod in self.lista_de_productos: # prod significa producto, lo puse asi para no confundir con el parametro producto
            if prod.nombre == producto.nombre: 
                prod.actualizar_cantidad(cantidad) # Llama al metodo actualizar_cantidad de la clase Producto porque esta en la lista de productos
    
    def generar_alerta(self, umbral_minimo):
        alertas = [prod.nombre for prod in self.lista_de_productos if prod.cantidad < umbral_minimo] # aca estoy poniendo una lista de los nombres de los productos que estan por debajo del umbral minimo
        return f"Productos por debajo del umbral: {', '.join(alertas)}" if alertas else "No hay ningun producto por debajo del umbral minimo determinado"