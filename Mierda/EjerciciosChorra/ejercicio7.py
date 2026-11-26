import pandas as pd
from pathlib import Path

datos = pd.read_csv(Path(__file__).resolve().parent / "sensores_industriales.csv")


print("El valor medio del consumo:")
print(datos["consumo"].mean())

print("\nLa temperatura mínima:")
print(datos["temperatura"].min())

print("\nLa humedad máxima:")
print(datos["humedad"].max())
