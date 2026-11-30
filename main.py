from clases.poo import *

inscripcion_actual = None

while True:
    print("1) registrar inscripcion")
    print("2) consultar detalles de la inscripcion")
    print("3) actualizar costo del curso")
    print("4) cambiar nombre del curso")
    print("5) aplicar descuento del 15%")
    print("6) salir")
    opcion = int(input("ingresa la opcion: "))

    if opcion == 1:
        nom = input("ingrese el nombre del estudiante: ")
        dni = input("ingrese el dni: ")
        nom_curso = input("ingrese el nombre del curso: ")
        dur = int(input("ingrese la duracion en semanas: "))
        
        cost = float(input("ingrese el costo del curso: "))
        while cost <= 0:
            print("error, el costo tiene que ser mayor a 0")
            cost = float(input("ingrese el costo del curso nuevamente: "))

        curso_nuevo = Curso(nom_curso, dur, cost)
        inscripcion_actual = Inscripcion(nom, dni, curso_nuevo)
        print("inscripcion registrada!")

    elif opcion == 2:
        if inscripcion_actual == None:
            print("no hay ninguna inscripcion registrada todavia")
        else:
            inscripcion_actual.getDetalles()

    elif opcion == 3:
        if inscripcion_actual == None:
            print("primero tenes que registrar una inscripcion")
        else:
            nuevo_c = float(input("ingrese el nuevo costo del curso: "))
            while nuevo_c <= 0:
                print("error, el costo tiene que ser mayor a 0")
                nuevo_c = float(input("ingrese el costo nuevamente: "))
            inscripcion_actual.curso.setCosto(nuevo_c)
            inscripcion_actual.actualizarTotal()
            print("costo actualizado!")

    elif opcion == 4:
        if inscripcion_actual == None:
            print("primero tenes que registrar una inscripcion")
        else:
            nuevo_n = input("ingrese el nuevo nombre del curso: ")
            inscripcion_actual.curso.setNombre(nuevo_n)
            print("nombre del curso cambiado!")

    elif opcion == 5:
        if inscripcion_actual == None:
            print("primero tenes que registrar una inscripcion")
        else:
            inscripcion_actual.aplicarDescuento()

    elif opcion == 6:
        break

    else:
        print("opcion invalida")