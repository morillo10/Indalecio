import pandas as pd
from pathlib import Path

datos = pd.read_csv(Path(__file__).resolve().parent / "sensores_industriales.csv")

print("Tipos de datos por columna:")
print(datos.dtypes)

print("\nValores ausentes por columna:")
print(datos.isna().sum())

print("\nFilas completas duplicadas:")
print(datos.duplicated().sum())