# Ejercicios de clase

Esta carpeta usa Python 3.14 y un entorno virtual `.venv` con **pandas** y **NumPy**.

## Empezar en VS Code

1. Abre esta carpeta (`Indalecio`) en VS Code.
2. Abre **Terminal > Nuevo terminal**. El perfil `Python (.venv)` activa el entorno automáticamente. Verás `(.venv)` al principio de la línea.
3. Ejecuta un ejercicio:

   ```powershell
   python .\EjerciciosChorra\Ejercicio1.py
   ```

También puedes usar el botón de ejecutar del editor. Si pide un intérprete, selecciona `.venv\Scripts\python.exe` con **Ctrl+Shift+P > Python: Seleccionar intérprete**.

## Usar las librerías

```python
import numpy as np
import pandas as pd
```

Para añadir otra librería, desde el terminal con `(.venv)`:

```powershell
python -m pip install nombre_del_paquete
```

## Volver a crear el entorno

Si necesitas recrearlo, ejecuta desde esta carpeta, en un terminal sin el entorno activado:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Después abre un terminal nuevo en VS Code.

El perfil del proyecto permite ejecutar el script de activación solo en su proceso de PowerShell; no cambia la política de ejecución de Windows para tu usuario.

Documentación: [entornos virtuales de Python](https://docs.python.org/es/3/library/venv.html).
