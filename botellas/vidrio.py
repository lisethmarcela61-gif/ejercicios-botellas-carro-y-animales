from botella import Botella

class Vidrio(Botella):

    def __init__(self, material, capacidad, forma, resistencia):
        super().__init__(material, capacidad, forma)
        self.resistencia = resistencia

    def __str__(self):
        return f"{super().__str__()} - Resiste bebidas calientes/frias {self.resistencia}"