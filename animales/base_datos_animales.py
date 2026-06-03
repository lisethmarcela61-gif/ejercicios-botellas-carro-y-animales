class Base_datos_animales:
    def __init__(self):
        self.base_datos_animales = []

    def guardar_datos(self, base_dato):
        self.base_datos_animales.append(base_dato)

    def ver_datos(self):
        if not self.base_datos_animales:
            print (f"No hay datos")

        else:
            for i, b in enumerate(self.base_datos_animales):
                print(i,b)

    def eliminar_datos(self, posicion):
        if 0 <= posicion < len(self.base_datos_animales):
            self.base_datos_animales.pop(posicion)

        else:
            print("Posicion invalida")

        return None