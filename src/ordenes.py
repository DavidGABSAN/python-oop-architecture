from tareas import Tarea

class Orden:
    def __init__(self, pnumfol: int):
        self.numfol = pnumfol
        self.lista_tareas = []

    """Este método crea una relación de composición entre las clases Orden y Tarea"""
    def agregar_tareas (self):
        while True:    
            nombre_tarea = input("Introduce el nombre de la tarea a añadir")
            objeto_tarea = Tarea(nombre_tarea)
            self.lista_tareas.append(objeto_tarea)
            parametro = input("¿Quieres introducir otra tarea? S/N").lower()
            while parametro != "s" and parametro != "n":
                parametro = input("Introduce S o N para sí o para no").lower()
            if parametro == "n": break
            