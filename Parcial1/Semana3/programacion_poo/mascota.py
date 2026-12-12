# Clase Mascota
class Mascota:

    # Constructor
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información
    def mostrar_informacion(self):
        print("\nInformación de la mascota:")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

    # Método para emitir un sonido
    def hacer_sonido(self):
        print("La mascota emite un sonido.")