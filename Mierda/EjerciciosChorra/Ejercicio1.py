import pandas as pd
import numpy as np

datos = pd.DataFrame({
    "bloques": ["Primero", "Segundo", "Tercero"],
    "valores": [1, 2, 3]
})

print(datos["valores"].isna().sum(),datos["valores"].duplicated().sum())
print(datos["bloques"].duplicated())
print(datos["valores"].value_counts())

print(datos["bloques"].nunique())