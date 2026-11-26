import pathlib as ptl

import pandas as pd


def cargar_datos_fichero(opcion, fichero):
    ruta = ptl.Path(__file__).resolve().parent / fichero

    if not ruta.is_file():
        print("No existe ese fichero")
        return None

    extension = ruta.suffix.lower()

    if extension == ".csv" and opcion == 1:
        return pd.read_csv(ruta)
    elif extension == ".json" and opcion == 2:
        return pd.read_json(ruta)
    else:
        print("La opción o extensión no se corresponde")
        return None


opcion_elegida = input(
    "Opciones de ficheros:\n\t1. CSV\n\t2. JSON\n\nOpción: "
)
fichero = input("Fichero: ")

try:
    opcion_elegida = int(opcion_elegida)
except ValueError:
    opcion_elegida = 0

print(cargar_datos_fichero(opcion_elegida, fichero))
