from animal import Animal

class Cocodrilo(Animal):
    def __init__(self, nombre, habitad, tamaño, instinto):
        super().__init__(nombre, habitad, tamaño)
        self.instinto = instinto

    def __str__(self):
        return f"{super().__str__()} - El cocodrilo tiene instintos: {self.instinto}"