import pandas as pd
from pathlib import Path


datos = pd.read_csv(Path(__file__).resolve().parent / "sensores_industriales.csv")

print("Cinco primeras filas:")
print(datos.head(5))

print("\nTres últimas filas:")
print(datos.tail(3))

print("\nDimensión del dataset:")
print(datos.shape)

print("\nNombres de las columnas:")
print(datos.columns.tolist())

print("\nNúmero de filas:", datos.shape[0])
print("Número de columnas:", datos.shape[1])

