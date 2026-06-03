from carro import Carro
from convertible import Convertible
from van import Van
from volqueta import Volqueta
from base_datos_carros import Base_datos_carro


bd = Base_datos_carro()

while True:
    print("1. Guardar Carro Convertible")
    print("2. Guardar Carro Van")
    print("3. Guardar carro Volqueta")
    print("4. Mostrar")
    print("5. Eliminar")
    print("6. Salir")

    op = input("Seleccione: ")

    if op == "1":
        color = input("Color: ")
        numero_puertas = input("Número de puertas: ")
        climatizacion = print("El convertible tiene climatizacion actualizada ")
        b = Convertible("Convertible", color, numero_puertas, climatizacion="climatizacion actualizada")
        bd.guardar_datos(b)

    if op == "2":
        color = input("Color: ")
        numero_puertas = input("Número de puertas: ")
        tipo_seguridad = print("La van tiene un nivel de seguridad medio-bajo ")
        b = Van("Van", color, numero_puertas, tipo_seguridad="medio_bajo")
        bd.guardar_datos(b)

    if op == "3":
        color = input("Color: ")
        numero_puertas = input("Número de puertas: ")
        arranque = print("la volqueta arranca solo con la llave mecanica")
        b = Volqueta("Volqueta", color, numero_puertas, arranque="solo con la llave mecanica")
        bd.guardar_datos(b)

    if op == "4":
        bd.ver_datos()

    if op == "5":
        pos = int(input("Posicion a eliminar: "))
        bd.eliminar_datos(pos)

    if op == "6":
        break