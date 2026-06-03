from animal import Animal

class Pato(Animal):
    def __init__(self, nombre, habitad, tamaño, movilidad):
        super().__init__(nombre, habitad, tamaño)
        self.movilidad = movilidad

    def __str__(self):
        return f"{super().__str__()} - Los patos se: {self.movilidad}"