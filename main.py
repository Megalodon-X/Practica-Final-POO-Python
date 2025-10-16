# Hacer las funciones para la interfaz de consola:

from clases.inventario import Inventario
from clases.mascota import Gato, Perro
from clases.cliente import Cliente
from clases.producto import Producto
from clases.venta import Venta

def registrar_mascota():
    tipo = input("Ingrese el tipo de mascota (Perro/Gato): ").strip().lower() # .strip() para eliminar espacios y .lower() para pasar a minusculas
    nombre = input("Ingrese el nombre de la mascota: ")
    edad = int(input("Edad de la mascota: "))
    salud = input("Estado de salud de la mascota: ")
    precio = float(input("Precio de la mascota: "))

    if tipo == "perro": # el == significa "es igual a" lo que va a la izquierda es igual a lo que va a la derecha
        raza = input("Ingrese la raza del perro: ")
        nivel_de_energia = input("Nivel de energia del perro: ")
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)
    elif tipo == "gato": 
        raza = input("Ingrese la raza del gato: ")
        independencia = input("Nivel de independencia del gato: ")
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else: # Si el usuario ingresa un tipo no reconocido
        print("Tipo de mascota no reconocido.")
        return
    
    return mascota # Esto hace que la funcion devuelva la mascota creada, lo que significa que podemos guardar el resultado de esta funcion en una variable. por ende, podemos hacer: mi_mascota = registrar_mascota() y mi_mascota sera la mascota creada.

def registrar_cliente():
    nombre = input("Nombre del cliente: ")
    telefono = input("Telefono del cliente: ")
    direccion = input("Direccion del cliente: ")
    cliente = Cliente(nombre, direccion, telefono)
    return cliente

def registrar_producto():
    nombre = input("Nombre del producto: ")
    categoria = input("Categoria del producto: ")
    precio = float(input("Precio del producto: "))
    cantidad = int(input("Cantidad del producto: "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto

def registrar_venta(clientes,inventario):
    nombre_cliente = input("Nombre del cliente: ")
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None) # Esto busca el cliente en la lista de clientes. las c es cada cliente en la lista de clientes. el next devuelve el primer cliente que cumple con la condicion, o None si no encuentra ninguno. Se pone solo c porque es una variable temporal que solo se usa en esta linea.
    if not cliente:
        print("Cliente no encontrado.")
        return
    
    productos = [] # Esto hace una lista vacia para guardar los productos que el cliente quiere comprar

    while True: # Esto hace un ciclo infinito, que solo se rompe cuando el usuario deja vacio el nombre del producto
        nombre_producto = input("Nombre del producto (deje vacio para terminar): ") # Si el usuario deja vacio el nombre del producto, se termina el ciclo
        if not nombre_producto: # Si el usuario deja vacio el nombre del producto, se termina el ciclo
            break
        producto = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None) # Esto busca el producto en la lista de productos del inventario
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrado en el inventario.")
    
    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("Venta registrada exitosamente.")
    else:
        print("No se agregaron productos a la venta.")

def mostrar_menu():
    print("\n--- Menú de gestion de Patas Felices ---") # \n es un salto de linea, lo que significa que el menu se imprime en una nueva linea
    print("1. Registrar mascota")
    print("2. Registrar cliente")
    print("3. Registrar producto")
    print("4. Registrar venta")
    print("5. Mostrar informacion acerca de Mascotas")
    print("6. Mostrar informacion acerca de Clientes")
    print("7. Mostrar informacion acerca de Productos")
    print("8. Generar alerta de inventario")
    print("9. Salir")

def main():
    mascotas = [] # Lista para guardar las mascotas registradas
    clientes = [] # Lista para guardar los clientes registrados
    inventario = Inventario() # Crear una instancia de Inventario

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print ("Mascota registrada exitosamente.")
        elif opcion == "2":
            cliente = registrar_cliente()
            if cliente:
                clientes.append(cliente)
                print("Cliente registrado exitosamente.")
        
        elif opcion == "3":
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto registrado exitosamente.")
        
        elif opcion == "4":
            registrar_venta(clientes,inventario) # Pasar la lista de clientes y el inventario a la funcion registrar_venta

        elif opcion == "5":
            for mascota in mascotas:
                print(mascota.mostrar_informacion())
                if isinstance(mascota, Perro) or isinstance(mascota, Gato):
                    print(mascota.mostrar_caracteristicas())
        elif opcion == "6":
            for cliente in clientes:
                print(cliente.mostrar_informacion())

        elif opcion == "7":
            for producto in inventario.lista_de_productos:
                print(producto.mostrar_informacion())
        elif opcion == "8":
            umbral_minimo = int(input("Ingrese el umbral minimo del inventario: "))
            print(inventario.generar_alerta(umbral_minimo))
        elif opcion == "9":
            print("Saliendo del sistema. ¡Gracias por usar Patas Felices APP!")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()