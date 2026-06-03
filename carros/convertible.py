from carro import Carro

class Convertible(Carro):
    def __init__(self, modelo, color, numero_puertas, climatizacion):
        super().__init__(modelo, color, numero_puertas)
        self.climatizacion = climatizacion

    def __str__(self):
        return f"{super().__str__()} - El convertible tiene: {self.climatizacion}"