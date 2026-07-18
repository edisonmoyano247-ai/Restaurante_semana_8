from abc import ABC, abstractmethod


class Bebida(ABC):
    """
    Clase base para las bebidas en catalogo del restaurante

    Esta clase reúne los atributos comunes de la bebida.

    Principio OCP:
    El sistema puede incorporar nuevas bebidas mediante nuevas
    clases hijas, sin modificar la estructura de esta clase base.
    """

    def __init__(self, nombre: str, precio: int) -> None:
        self._nombre = nombre
        self._precio= precio

    @property
    def nombre(self) -> str:
        """Devuelve el nombre de la bebida"""
        return self._nombre

    @property
    def precio(self) -> int:
        """Devuelve el precio de la bebida."""
        return self._precio

    @abstractmethod
    def mostrar_informacion(self) -> str:
        """
        Define el comportamiento que todas las clases hijas deben cumplir.

        Principio LSP:
        Cualquier clase hija debe poder utilizarse como un material
        bibliográfico y proporcionar su información correctamente.
        """
        raise NotImplementedError