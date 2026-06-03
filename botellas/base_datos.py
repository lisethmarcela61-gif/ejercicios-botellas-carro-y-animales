class Base_datos:
    def __init__(self):
        self.base_datos = []

    def guardar_datos(self, base_dato):
        self.base_datos.append(base_dato)

    def ver_datos(self):
        if not self.base_datos :
            print (f"No hay datos")

        else:
            for i, b in enumerate(self.base_datos):
                print(i,b)

    def eliminar_datos(self, posicion):
        if 0 <= posicion < len(self.base_datos):
            self.base_datos.pop(posicion)

        else:
            print("Posicion invalida")

        return None