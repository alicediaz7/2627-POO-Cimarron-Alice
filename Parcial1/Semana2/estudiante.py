class Estudiante:

    def __init__(self, nombre, carrera, edad):
        self.nombre = nombre
        self.carrera = carrera
        self.edad = edad

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Carrera:", self.carrera)
        print("Edad:", self.edad)

    def estudiar(self):
        print(self.nombre, "está estudiando Programación Orientada a Objetos.")


# Objeto 1
estudiante1 = Estudiante(
    "Karina",
    "Tecnologías de la Información",
    20
)

# Objeto 2
estudiante2 = Estudiante(
    "Alicia",
    "Tecnologías de la Información",
    18
)

print("ESTUDIANTE 1")
estudiante1.mostrar_datos()
estudiante1.estudiar()

print()

print("ESTUDIANTE 2")
estudiante2.mostrar_datos()
estudiante2.estudiar()