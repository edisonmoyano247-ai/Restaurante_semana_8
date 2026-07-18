from restaurante_app.modelos.producto import Producto
from restaurante_app.modelos.bebida import Bebida 
from restaurante_app.modelos.cliente import Cliente

class Restaurante:
    """
    Servicio encargado de administrar el menú (productos) y los clientes del restaurante.
    
    Principio SRP:
    Su única responsabilidad es gestionar las colecciones internas del negocio.
    """
   
    def __init__(self) -> None:
      
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []
        
    # ==================================================
    #   Métodos para gestionar Productos (Comidas, Bebidas, etc.)
    # ==================================================
    
    def agregar_producto(self, producto: Producto) -> str:
        """
        Agrega un producto al menú del restaurante si no existe.
        """
       
        if self.buscar_producto(producto.nombre) is not None:
            return f"El producto '{producto.nombre}' ya está registrado en el menú."

        self._productos.append(producto)
        return f"Producto '{producto.nombre}' agregado con éxito."

    def listar_productos(self) -> list[str]:
        """
        Devuelve una lista con la información de todos los productos.
        Aprovecha el polimorfismo si Producto o Bebida tienen mostrar_informacion().
        """
        return [producto.mostrar_informacion() for producto in self._productos]

    def buscar_producto(self, nombre: str) -> Producto | None:
        """
        Busca un producto en el menú por su nombre (insensible a mayúsculas).
        """
        for producto in self._productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    # ==================================================
    #   Métodos para gestionar Clientes
    # ==================================================

    def agregar_cliente(self, cliente: Cliente) -> str:
        """
        Agrega un cliente al registro del restaurante si su ID no existe.
        """
        if self.buscar_cliente(cliente.identificador) is not None:
            return f"Ya existe un cliente con el ID: {cliente.identificador}."

        self._clientes.append(cliente)
        return f"Cliente '{cliente.nombre}' registrado con éxito."

    def listar_clientes(self) -> list[str]:
        """
        Devuelve la lista con la información formateada de los clientes.
        """
        return [cliente.mostrar_informacion() for cliente in self._clientes]

    def buscar_cliente(self, identificador: str) -> Cliente | None:
        """
        Busca un cliente por su identificador único.
        Nota: Cambiado a 'str' para coincidir con la clase Cliente anterior.
        """
        for cliente in self._clientes:
            if cliente.identificador == identificador:
                return cliente
        return None