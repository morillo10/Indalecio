import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

meses = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
temperatura_media = [8,6,12,19,28,35,39,37,32,21,14,8]
humedad_media = [80, 75, 70, 65, 60, 55, 50, 55, 60, 65, 70, 75]

plt.plot(meses, temperatura_media, color='red', marker='o', linestyle='solid')
plt.plot(meses, humedad_media, color='blue', marker='s', linestyle='dashed')
plt.xlabel('Meses')
plt.ylabel('Temperatura/Humedad')
plt.title('Clima')
plt.legend(['Temperatura', 'Humedad'])
plt.show()