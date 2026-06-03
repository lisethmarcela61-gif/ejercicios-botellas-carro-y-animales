class Base_datos_carro:
    def __init__(self):
        self.base_datos_carro = []

    def guardar_datos(self, base_dato):
        self.base_datos_carro.append(base_dato)

    def ver_datos(self):
        if not self.base_datos_carro:
            print (f"No hay datos")

        else:
            for i, b in enumerate(self.base_datos_carro):
                print(i,b)

    def eliminar_datos(self, posicion):
        if 0 <= posicion < len(self.base_datos_carro):
            self.base_datos_carro.pop(posicion)

        else:
            print("Posicion invalida")

        return None