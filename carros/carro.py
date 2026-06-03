class Carro:
    def __init__(self, modelo, color, numero_puertas):
        self.modelo = modelo
        self.color = color
        self.numero_puertas = numero_puertas

    def get_modelo(self):
        return self.modelo

    def get_color(self):
        return self.color
    
    def get_numero_puertas(self):
        return self.numero_puertas
    
    def __str__(self):
        return f"Modelo: {self.modelo} - Color: {self.color} - Numero de puertas: {self.numero_puertas} "
