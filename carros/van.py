from carro import Carro

class Van(Carro):
    def __init__(self, modelo, color, numero_puertas, tipo_seguridad):
        super().__init__(modelo, color, numero_puertas)
        self.tipo_seguridad = tipo_seguridad

    def __str__(self):
        return f"{super().__str__()} - La van tiene un nivel de seguridad: {self.tipo_seguridad}"