from personas import Mecanico

class Equipo:
    def __init__(self, pnombre: str):
        self.nombre = pnombre
        self.lista_mecanicos = []

    """Este método crea una relación de agregación entre las clases Equipo y Mecanico"""
    def agregar_mecanico(self, mecanico: Mecanico):
        self.lista_mecanicos.append(mecanico)

