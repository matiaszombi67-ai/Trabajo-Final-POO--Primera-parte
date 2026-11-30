class Curso:
    def __init__(self, nombre, duracion, costo):
        self.nombre = nombre
        self.duracion = duracion
        self.costo = costo

    def getInfo(self):
        print("curso: ", self.nombre)
        print("duracion (semanas): ", self.duracion)
        print("costo: ", self.costo)

    def setCosto(self, nuevo_costo):
        self.costo = nuevo_costo

    def setNombre(self, nuevo_nombre):
        self.nombre = nuevo_nombre


class Inscripcion:
    def __init__(self, estudiante, dni, curso):
        self.datos_alumno = {
            "nombre": estudiante,
            "dni": dni
        }
        self.curso = curso
        self.total = curso.costo

    def getDetalles(self):
        print("nombre del estudiante: ", self.datos_alumno["nombre"])
        print("dni: ", self.datos_alumno["dni"])
        self.curso.getInfo()
        print("costo total a pagar: ", self.total)

    def aplicarDescuento(self):
        if self.curso.duracion > 28:
            descuento = self.curso.costo * 0.15
            self.total = self.curso.costo - descuento
            print("se aplico el descuento del 15%! nuevo total: ", self.total)
        else:
            print("no aplica descuento, el curso tiene que superar los 7 meses (28 semanas)")

    def actualizarTotal(self):
        self.total = self.curso.costo