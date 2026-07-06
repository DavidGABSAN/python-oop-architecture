from abc import ABC, abstractmethod

class Persona(ABC):
    def __init__(self, pnombre: str, pdni: str):
        self.nombre = pnombre
        self.dni = pdni

    @abstractmethod
    def mostrar_identidad(self):
        """Este método obliga a que la clase sea abstracta."""
        pass

"""Todos heredan de persona"""

class Empleado(Persona): #hereda de abc y persona, evitamos que se puedan crear objetos Empleado
    def __init__ (self, pnombre: str, pdni: str):
        super().__init__(pnombre, pdni)

        @abstractmethod
        def mostrar_identidad(self):
            """Este método obliga a que la clase sea abstracta."""
            pass

"""Mecánico y Administrativo heredan de Empleado, que a su vez heredan de persona"""

class Mecanico(Empleado):
    def __init__(self, pnombre: str, pdni: str, pespecialidad: str):
        super().__init__(pnombre, pdni)
        self.especialidad = pespecialidad

    """Este método crea una relación de asociación entre las clases Cliente y Mecanico"""
    def recibir_cliente(self, pcliente: Cliente):
        print(f"Cliente: {pcliente.nombre} con DNI: {pcliente.dni} tiene el coche listo, puede pasar a recogerlo.")

class Administrativo(Empleado):
    def __init__(self, pnombre: str, pdni: str, pextension: int):
        super().__init__(pnombre, pdni)
        self.extension = pextension

class Cliente(Persona):
    def __init__(self, pnombre: str, pdni: str):
        super().__init__(pnombre, pdni)