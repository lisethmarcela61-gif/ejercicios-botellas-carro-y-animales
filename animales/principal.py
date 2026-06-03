from animal import Animal
from caballo import Caballo
from cocodrilo import Cocodrilo
from pez import Pez
from escarabajo import Escarabajo
from pato import Pato
from base_datos_animales import Base_datos_animales

bd = Base_datos_animales()

while True:
    print("1. Guardar animal caballo")
    print("2. Guardar animal cocodrilo")
    print("3. Guardar animal pez")
    print("4. Guardar animal escarabajo")
    print("5. Guardar animal pato")
    print("6. Mostrar")
    print("7. Eliminar")
    print("8. Salir")

    op = input("Seleccione: ")

    if op == "1":
        habitad = input("Habitad: ")
        tamaño = input("Tamaño: ")
        alimentacion = print("El caballo se alimenta de pasto ")
        b = Caballo("Caballo", habitad, tamaño, alimentacion="pasto")
        bd.guardar_datos(b)

    if op == "2":
        habitad = input("Habitad: ")
        tamaño = input("Tamaño: ")
        instinto = print("El cocodrilo tiene instintos agresivos/asesinos ")
        b = Cocodrilo("Cocodrilo", habitad, tamaño, instinto="agresivos/asesinos")
        bd.guardar_datos(b)

    if op == "3":
        habitad = input("Habitad: ")
        tamaño = input("Tamaño: ")
        reproduccion = print("Los peces se reproducen sexualmente")
        b = Pez("Pez", habitad, tamaño, reproduccion="reproducen sexualmente")
        bd.guardar_datos(b)

    if op == "4":
        habitad = input("Habitad: ")
        tamaño = input("Tamaño: ")
        adaptacion = print("El escarabajo se adapta para la supervivencia")
        b = Escarabajo("Escarabajo", habitad, tamaño, adaptacion="adapta para la supervivencia")
        bd.guardar_datos(b)

    if op == "5":
        habitad = input("Habitad: ")
        tamaño = input("Tamaño: ")
        movilidad = print("los patos se movilizan por tierra y agua")
        b = Pato("Pato", habitad, tamaño, movilidad="movilizan por tierra y agua")
        bd.guardar_datos(b)

    if op == "6":
        bd.ver_datos()

    if op == "7":
        pos = int(input("Posicion a eliminar: "))
        bd.eliminar_datos(pos)

    if op == "8":
        break