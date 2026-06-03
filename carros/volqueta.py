from carro import Carro

class Volqueta(Carro):
    def __init__(self, modelo, color, numero_puertas, arranque):
        super().__init__(modelo, color, numero_puertas)
        self.arranque = arranque

    def __str__(self):
        return f"{super().__str__()} - la volqueta arranca: {self.arranque}"