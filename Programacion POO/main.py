from mascota import Mascota
def main():
  mascota1 = Mascota("Tokyo", 2, "perro")
  mascota2 = Mascota("coky", 1, "gato")

  mascotas = [mascota1, mascota2]

  for mascota in mascotas:
        print(f"\nMascota: {mascota.nombre}")
        print(mascota.mostrar_info())
        print(mascota.hacer_sonido())
if __name__ == "__main__":
    main()