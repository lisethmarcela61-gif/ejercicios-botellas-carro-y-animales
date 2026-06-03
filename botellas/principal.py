from botella import Botella
from plastico import Plastico
from vidrio import Vidrio
from base_datos import Base_datos


bd = Base_datos()

while True:
    print("1. Guardar botella Plastico")
    print("2. Guardar botella vidrio")
    print("3. Mostrar")
    print("4. Eliminar")
    print("5. Salir")

    op = input("Seleccione: ")

    if op == "1":
        capacidad = input("Capacidad: ")
        forma = input("Forma: ")
        reutilizar = input("Reutilizable ¿Si / No? ")
        b = Plastico("Plastico", capacidad, forma, reutilizar)
        bd.guardar_datos(b)

    if op == "2":
        capacidad = input("Capacidad: ")
        forma = input("Forma: ")
        reistencia = input("Resiste bebidas calientes/frias ¿Si / No? ")
        b = Vidrio("Vidrio", capacidad, forma, reistencia)
        bd.guardar_datos(b)

    if op == "3":
        bd.ver_datos()

    if op == "4":
        pos = int(input("Posicion a eliminar: "))
        bd.eliminar_datos(pos)

    if op == "5":
        break