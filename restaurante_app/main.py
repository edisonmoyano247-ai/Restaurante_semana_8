from .modelos.producto import Producto
from .modelos.bebida import Bebida
from .modelos.cliente import Cliente
from .servicios.restaurante import Restaurante

def mostrar_menu() -> None:
    """Presenta las opciones disponibles en la consola."""
    print("\n========================================")
    print("      SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto (Comida)")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("__________________________________________")
    print("4. Listar productos y bebidas")
    print("5. Listar clientes")
    print("__________________________________________")
    print("0. Salir")
    print("========================================")


def registrar_producto(restaurante: Restaurante) -> None:
    """Solicita los datos y añade un Producto  al restaurante."""
    print("\n--- REGISTRAR PRODUCTO ---")

    nombre = input("Nombre del plato: ").strip()
    categoria = input("Categoría (Entrada/Fuerte/Postre): ").strip()

    try:
        precio = int(input("Precio: "))
    except ValueError:
        print("El precio debe ser un valor numérico entero.")
        return

    if precio <= 0:
        print("El precio debe ser mayor que cero.")
        return

    producto = Producto(nombre=nombre, categoria=categoria, precio=precio)
    resultado = restaurante.agregar_producto(producto)
    print(resultado)


def registrar_bebida(restaurante: Restaurante) -> None:
    """Solicita los datos y añade una Bebida al restaurante."""
    print("\n--- REGISTRAR BEBIDA ---")

    nombre = input("Nombre de la bebida: ").strip()

    try:
        precio = int(input("Precio: "))
    except ValueError:
        print("El precio debe ser un valor numérico entero.")
        return

    if precio <= 0:
        print("El precio debe ser mayor que cero.")
        return

    
    bebida = Bebida(nombre=nombre, precio=precio)
    resultado = restaurante.agregar_producto(bebida)
    print(resultado)


def registrar_cliente(restaurante: Restaurante) -> None:
    """Solicita los datos y registra un Cliente."""
    print("\n--- REGISTRAR CLIENTE ---")

    nombre = input("Nombre completo: ").strip()
    correo = input("Correo electrónico: ").strip()
    identificador = input("Identificador único (ID): ").strip()

    cliente = Cliente(nombre=nombre, correo=correo, identificador=identificador)
    resultado = restaurante.agregar_cliente(cliente)
    print(resultado)


def mostrar_productos(restaurante: Restaurante) -> None:
    """Muestra todos los productos y bebidas registrados."""
    productos = restaurante.listar_productos()

    if not productos:
        print("\nNo existen productos ni bebidas registrados en el menú.")
        return

    print("\n=== MENÚ DEL RESTAURANTE ===")
    for informacion in productos:
        print(informacion)


def mostrar_clientes(restaurante: Restaurante) -> None:
    """Muestra todos los clientes registrados."""
    clientes = restaurante.listar_clientes()

    if not clientes:
        print("\nNo existen clientes registrados.")
        return

    print("\n=== CLIENTES REGISTRADOS ===")
    for informacion in clientes:
        print(informacion)


def main() -> None:
    """Punto de entrada principal de la aplicación."""
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            registrar_bebida(restaurante)

        elif opcion == "3":
            registrar_cliente(restaurante)

        elif opcion == "4":
            mostrar_productos(restaurante)

        elif opcion == "5":
            mostrar_clientes(restaurante)

        elif opcion == "0":
            print("\nGracias por utilizar el sistema Restaurante. ¡Hasta luego!")
            break

        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()