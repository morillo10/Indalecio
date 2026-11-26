# Ejemplo de ejercicio descargado una imagen (dato no estructurado)

from PIL import Image

datos = Image.open("Horario Clase.jpg")
print(datos.size)