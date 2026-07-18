class Cliente:
    """
    Representa un cliente registrado en el restaurante.

    Principio SRP:
    Esta clase solamente administra la información propia de un usuario.
    No registra materiales ni controla el menú del programa.
    """

    def __init__(
        self,
        nombre: str,
        correo: str,
        identificador: str,
    ) -> None:
        
        self._nombre = nombre
        self._correo = correo
        self._identificador = identificador
   
    @property
    def nombre(self) -> str:
        """Devuelve el nombre del cliente."""
        return self._nombre

    @property
    def correo(self) -> str:
        """Devuelve el correo electrónico del usuario."""
        return self._correo

    @property
    def identificador(self) -> str:
        """Devuelve la identificación del usuario."""
        return self._identificador

    def mostrar_informacion(self) -> str:
        return (
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo} | "
            f"ID: {self.identificador}"
        )