# Funciones para la interfaz de consola

from clases.clientes import Cliente
from clases.inventario import Inventario
from clases.mascotas import Gato, Perro
from clases.productos import Producto
from clases.venta import Venta


def Registrar_mascota():
    tipo = input("Ingrese el tipo de mascota (Perro/Gato): ").strip().lower()
    nombre = input("Nombre de la mascota: ")
    edad = int (input("Edad de la mascota: "))
    salud = input ("Estado de salud de la mascota: ")
    precio = float (input("Precio de la mascota: "))

    if tipo == "perro":
        raza = input("Raza del perro: ")
        nivel_de_energia = input("Nivel de energía del perro (Bajo/Medio/Alto): ")
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)   
    elif tipo == "gato":
        raza = input("Raza del gato: ")
        independencia = input("Nivel de independencia del gato (Bajo/Medio/Alto): ")
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no válido. Intente de nuevo.")
        return None
    return mascota

def Registrar_cliente():
    nombre = input("Nombre del cliente: ")
    direccion = input("Dirección del cliente: ")
    telefono = input("Teléfono del cliente: ")
    
    cliente = Cliente (nombre, direccion, telefono)
    return cliente

def Registrar_producto ():
    nombre = input("Nombre del producto: ")
    categoria = input ("Categoría del producto: ")
    precio = float (input("Precio del producto: "))
    cantidad = int (input("Cantidad del producto: "))
    producto = Producto (nombre, categoria, precio, cantidad)
    return producto

def registrar_venta(cliente, inventario):
    nombre_cliente = input("Nombre del cliente: ")
    cliente = next((c for c in cliente if c.nombre == nombre_cliente), None)
    if not cliente:
        print("Cliente no encontrado. Registre al cliente primero.")
        return
    
    productos = []

    while True :
        nombre_producto = input("Ingrese el nombre del producto a comprar (o 'salir' para finalizar): ")
        if nombre_producto.lower() == 'salir':
            break
        
        producto = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None)
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrado en el inventario")

    if productos:
        venta = Venta (cliente, productos)
        venta.registrar_venta()
        print ("La venta se ha registrado correctamente.")
    else: 
        print("No se han seleccionado productos para la venta.")

def mostrar_menu():
    print("\n--- Menú de la Tienda de Mascotas ---")
    print("1. Registrar Mascota")
    print("2. Registrar Cliente")
    print("3. Registrar Producto")
    print("4. Registrar Venta")
    print("5. Mostrar información acerca de Mascotas")
    print("6. Mostrar información acerca de Clientes")
    print("7. Mostrar información acerca de Productos")
    print("8. Generar alerta de inventario")
    print("9. Salir")
    
def main():
    inventario = Inventario()
    clientes = []
    mascotas = []

    while True:
        mostrar_menu ()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            mascota = Registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print("Mascota registrada exitosamente.")
        elif opcion == '2':
            cliente = Registrar_cliente()
            if cliente:
                clientes.append(cliente)
                print("Cliente registrado exitosamente.")
        elif opcion == '3':
            producto = Registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto registrado exitosamente.")
        elif opcion == '4':
            registrar_venta(clientes, inventario)
        elif opcion == '5':
            for mascota in mascotas :
                print(mascota.mostrar_informacion())
                if isinstance(mascota, Perro) or isinstance(mascota, Gato):
                    print(mascota.mostra_caracteristicas())
        elif opcion == '6':
            for cliente in clientes:
                print(cliente.mostrar_informacion())
        elif opcion == '7':
            for producto in inventario.lista_de_productos:
                print(producto.mostrar_informacion())
        elif opcion == '8':
            umbral = int(input("Ingrese el umbral mínimo del inventario para generar alertas: "))
            print (inventario.generar_alerta(umbral_minimo=umbral))
        elif opcion == '9':
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo")

if __name__ == "__main__":
    main()
            