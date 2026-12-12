# Registro de Mascotas

Proyecto sencillo desarrollado en Python para comparar dos formas de organizar
un programa: **programación tradicional** y **programación orientada a objetos**
(POO).

## Contenido

- [`Programacion_tradicional/Tradicional.py`](../Programacion_tradicional/Tradicional.py)
- [`mascota.py`](mascota.py)
- [`main.py`](main.py)
- [`readme.md`](readme.md)

## Descripción

El programa permite trabajar con información de mascotas como su nombre, edad
y especie.

- La versión tradicional utiliza una lista y funciones independientes.
- La versión POO representa cada mascota mediante la clase `Mascota`.

### Funcionalidades

- Registrar una mascota desde consola.
- Mostrar el nombre, la edad y la especie.
- Mostrar información de mascotas creadas como objetos.
- Imprimir un sonido según la especie.

## Ejecución

Se requiere tener instalado **Python 3**.

### Versión tradicional

Desde la raíz del proyecto:

```powershell
python ".\Programacion_tradicional\Tradicional.py"
```

El programa solicita por consola el nombre, la edad y la especie de una mascota.

### Versión con POO

Desde la carpeta `Programacion POO`:

```powershell
cd ".\Programacion POO"
python main.py
```

El programa crea dos mascotas predefinidas:

- Tokyo: perro de 2 años.
- Coky: gato de 1 año.

## Ejemplo de salida

```text
Mascota: Tokyo
Nombre: Tokyo, Edad: 2, Especie: perro
Guau!

Mascota: coky
Nombre: coky, Edad: 1, Especie: gato
Miau!
```

## Clases y funciones principales

### `Mascota`

Definida en `mascota.py`.

- `__init__(nombre, edad, especie)`: inicializa los datos de una mascota.
- `mostrar_info()`: devuelve la información de la mascota.
- `hacer_sonido()`: devuelve un sonido para perros y gatos.

### Funciones tradicionales

Definidas en `Tradicional.py`.

- `registrar_mascota()`: solicita los datos y registra una mascota.
- `mostrar_mascotas(Mascota)`: muestra todas las mascotas registradas.

## Autor

Kim Quezada
