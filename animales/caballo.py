from animal import Animal

class Caballo(Animal):
    def __init__(self, nombre, habitad, tamaño, alimentacion):
        super().__init__(nombre, habitad, tamaño)
        self.alimentacion = alimentacion

    def __str__(self):
        return f"{super().__str__()} - El caballo se alimenta de: {self.alimentacion}"