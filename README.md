Creación de un sistema de gestión de restaurante, aplicando los principios de responsabilidad única, abierto/cerrado y sustitución de Liskov.

Estudiante: Moyano Teca Edison Humberto
Asignatura: Programación Orientada a Objetos 
Tarea: Semana 7

Descripción del Proyecto
Este proyecto consiste desarrollar un sistema mejorado de un restaurante, los principios de responsabilidad única, abierto/cerrado y sustitución de Liskov, el cual debe permitir registrar y listar productos, bebidas y clientes mediante un menú interactivo ejecutado desde consola,en la clase bebida se usó el decorador @abstractmethod y encapsulación mediante @property y una arquitectura modular por capas de la POO: en el cual se considero dentro del archivo modelos a los archivos, producto, bebida y cliente, mientras que en el archivo servicios se incorporó el archivo restaurante, además del archivo ejecutable main.

## Estructura del Proyecto
El repositorio está organizado de forma modular de acuerdo con la siguiente estructura de carpetas y archivos, es importante indicar que se aplicaron constructores, decoradores, encapsulación mediante @property y una arquitectura modular por capas.


```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
