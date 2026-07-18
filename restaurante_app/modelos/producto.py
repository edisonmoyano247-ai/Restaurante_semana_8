class Producto:
  
    def __init__(
        self, 
        nombre: str, 
        categoria: str, 
        precio: int, 
        disponible: bool = True
    ) -> None:
        
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio
        self._disponible = disponible

    @property
    def nombre(self) -> str:
        return self._nombre
    
    @property
    def categoria(self) -> str:
        """Devuelve la categoría del producto (Entrada/Fuerte/Postre)."""
        return self._categoria

    @property
    def precio(self) -> int:
        return self._precio

    @property
    def disponible(self) -> bool:
        return self._disponible
    
    def mostrar_informacion(self) -> str:
        # Usamos un operador ternario para mostrar "Disponible" o "Agotado" de forma limpia
        estado = "Disponible" if self._disponible else "Agotado"
        
        return (
            f"Nombre: {self._nombre} | "
            f"Categoria: {self._categoria} | "
            f"Precio: ${self._precio} | "
            f"Estado: {estado}"
        )