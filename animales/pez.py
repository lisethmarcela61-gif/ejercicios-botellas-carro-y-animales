from animal import Animal

class Pez(Animal):
    def __init__(self, nombre, habitad, tamaño, reproduccion):
        super().__init__(nombre, habitad, tamaño)
        self.reproduccion = reproduccion

    def __str__(self):
        return f"{super().__str__()} - Los peces se: {self.reproduccion}"