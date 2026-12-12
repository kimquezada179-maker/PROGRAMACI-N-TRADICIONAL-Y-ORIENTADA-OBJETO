Mascota=[]
def registrar_mascota():  
    print("\nIngrese los datos de la mascota")
    nombre=input("Ingrese el nombre de la mascota: ").strip()
    edad=int(input("Ingrese la edad de la mascota: ").strip())
    especie=input("Ingrese la especie de la mascota: ").strip()
    Mascota.append((nombre, especie, edad))
    print("Mascota registrada correctamente.\n")

def mostrar_mascotas(Mascota):
    print("\nMascotas registradas:")
    if not Mascota:
        print("No hay mascotas registradas.")
    else:
        for mascota in Mascota:
            print(f"   Nombre : {mascota[0]}")
            print(f"   Especie: {mascota[1]}")
            print(f"   Edad   : {mascota[2]} años")
registrar_mascota()
mostrar_mascotas(Mascota)