class Mascota:
    def __init__(self, nombre, edad, especie):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
    def mostrar_info(self):
        return f"Nombre: {self.nombre}, Edad: {self.edad}, Especie: {self.especie}"
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            return "Guau!"
        elif self.especie.lower() == "gato":
            return "Miau!"
        else:
            return "Sonido desconocido."