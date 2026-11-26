import pandas as pd
from pathlib import Path

datos = pd.read_csv(Path(__file__).resolve().parent / "sensores_industriales.csv")

print("Primeras cinco lineas del dataset")
print(datos.head(5))

print("\nUltimas tres filas del dataset")
print(datos.tail(3))

print("\nLa dimension del dataset es:")
print(datos.shape)

print("\nLos nombres de las columnas del dataset:")
print(datos.columns.to_list())

print("\nNumero de filas:")
print(datos.shape[0])

print("\nNumero de Columnas:")
print(datos.shape[1])
