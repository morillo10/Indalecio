# Ejercicios de la unidad 2

## Ejercicio 1

Una empresa industrial ha desarrollado un modelo de visión artificial para detectar productos defectuosos. Antes de ponerlo en producción, el departamento de IA necesita calcular su rendimiento y comprobar que cumple los requisitos mínimos.

Estos son los datos que sabemos:
- Imágenes evaluadas: 1.200
- Clasificaciones correctas: 1.116
- Confianza de la última predicción: 0.94
- Exactitud mínima exigida: 0.90
- Confianza mínima exigida. 0.85
- Pruebas de seguridad superadas: True
- Modelo activo: True

Crea un programa que:
- Tenga definidas las variables y constantes adecuadas para hacer fácil la lectura del código
- Calcule el número de clasificaciones que están mal.
- Calcule la exactitud del modelo en porcentaje.
- Compruebe que la exactiid alcanza el mínimo exigido.
- Compruebe que la última predicción supera o no el umbral de confianza
- Determine si el modelo se puede poner en producción (exactitud, pruebas de seguridad y modelo activo)
- Determine si la última predicción puede aceptarse automáticamente siempre que el modelo esté autorizado para pro y su confianza alcance el umbral.
- Muestre todos los resultados

---

## Ejercicio 2

Una empresa de ciberseguridad ha desarrollado un modelo de Inteligencia Artificial para detectar correos electrónicos fraudulentos (phishing). Antes de ponerlo en producción, el departamento de IA necesita evaluar su rendimiento y comprobar que cumple los requisitos mínimos de seguridad.

Estos son los datos que sabemos:
- Correos electrónicos analizados: 2.500
- Correos clasificados correctamente: 2.350
- Correos fraudulentos detectados: 420
- Correos fraudulentos no detectados: 30
- Confianza de la última predicción: 0.91
- Exactitud mínima exigida: 0.92
- Tasa máxima de fraudes no detectados: 0.08
- Confianza mínima para bloquear automáticamente: 0.90
- Sistema de seguridad habilitado: True
- Modelo actualizado: True

Crea un programa que:
- Tenga definidas las variables y constantes adecuadas para hacer fácil la lectura del código.
- Calcule el número de correos clasificados incorrectamente.
- Calcule la exactitud del modelo en porcentaje.
- Calcule la tasa de correos fraudulentos no detectados.
- Compruebe que la exactitud alcanza el mínimo exigido.
- Compruebe que la tasa de fraudes no detectados no supera el máximo permitido.
- Determine si el modelo se puede poner en producción (exactitud, tasa de fraudes no detectados, sistema de seguridad habilitado y modelo actualizado).
- Determine si el último correo, suponiendo que ha sido clasificado como fraudulento, puede bloquearse automáticamente, siempre que el modelo esté autorizado para producción y su confianza alcance el umbral.
- Muestre todos los resultados.

---

## Ejercicio 3

Una empresa de comercio electrónico ha desarrollado un modelo de Inteligencia Artificial para predecir la demanda de sus productos y automatizar los pedidos a proveedores. Antes de utilizarlo, el departamento de IA necesita comprobar su rendimiento y determinar si cumple los requisitos establecidos.

Estos son los datos que sabemos:
- Predicciones realizadas: 800
- Predicciones dentro del margen de error permitido: 728
- Demanda real del último producto: 500 unidades
- Demanda estimada por el modelo: 470 unidades
- Porcentaje mínimo de predicciones aceptables: 0.90
- Error porcentual máximo permitido: 0.10
- Stock actual del producto: 120 unidades
- Stock mínimo de seguridad: 150 unidades
- Modelo validado: True
- Conexión con proveedores disponible: True
- Sistema de pedidos automáticos habilitado: True

Crea un programa que:
- Tenga definidas las variables y constantes adecuadas para hacer fácil la lectura del código.
- Calcule el número de predicciones que han quedado fuera del margen de error permitido.
- Calcule el porcentaje de predicciones aceptables.
- Compruebe que el porcentaje de predicciones aceptables alcanza el mínimo exigido.
- Calcule el error absoluto entre la demanda real y la demanda estimada.
- Calcule el error porcentual de la última predicción respecto a la demanda real.
- Compruebe que el error porcentual no supera el máximo permitido.
- Determine si el modelo está autorizado para generar pedidos automáticos (predicciones aceptables, modelo validado y conexión con proveedores).
- Compruebe si el stock actual está por debajo del mínimo de seguridad.
- Determine si se puede realizar un pedido automático, siempre que el modelo esté autorizado, el error de la última predicción sea aceptable, el stock esté por debajo del mínimo y el sistema de pedidos automáticos esté habilitado.
- Muestre todos los resultados.

---

## Ejercicio 4

Una empresa inmobiliaria está desarrollando un modelo de Inteligencia Artificial para estimar el precio de las viviendas a partir de sus características.

Para probar el funcionamiento de una futura aplicación, necesita un programa que permita introducir las características de una vivienda y calcular una primera estimación simplificada de su precio.

La empresa utiliza los siguientes parámetros:
- Precio base por metro cuadrado: 1.800 €
- Incremento por cada habitación: 5.000 €
- Incremento por disponer de garaje: 12.000 €
- Incremento por disponer de ascensor: 8.000 €

Crea un programa que:
- Defina las constantes adecuadas para los precios establecidos.
- Solicite al usuario la superficie de la vivienda en metros cuadrados.
- Solicite el número de habitaciones.
- Pregunte si dispone de garaje (si/no).
- Pregunte si dispone de ascensor (si/no).
- Convierta los datos introducidos a los tipos adecuados.
- Calcule el precio estimado de la vivienda teniendo en cuenta la superficie, las habitaciones y las características adicionales.
- Muestre un informe con las características de la vivienda y el precio estimado, utilizando f-strings y mostrando el resultado con dos decimales.

---

## Ejercicio 5

A partir de las siguientes variables:

```python
id_opinion = "1058"
opinion = "   EL PRODUCTO ES BUENO, PERO EL ENVÍO FUE LENTO.   "
confianza = "0.927856"
categoria = "RECLAMACION_ENVIO"
```

Realiza lo siguiente:
1. Declara las variables proporcionadas.
2. Convierte el identificador de opinión a número entero.
3. Convierte la confianza a número decimal.
4. Normaliza la opinión eliminando espacios iniciales y finales y convirtiéndola a minúsculas.
5. Sustituye los guiones bajos de la categoría por espacios y conviértelo a minúsculas.
6. Calcula el número de caracteres de la opinión normalizada.
7. Calcula el número de palabras utilizando split().
8. Comprueba cuántas veces aparece la palabra "producto".
9. Muestra la confianza como porcentaje con dos decimales.
10. Muestre un informe final con todos los datos procesados.

## Ejercicio 6

Indica si aparece el término error en un log y cuántas veces aparece:

log = "INFO: Sistema iniciado. ERROR: No se pudo cargar el modelo. INFO: Datos procesados. ERROR: Fallo de conexión. WARNING: Memoria insuficiente. ERROR: Predicción fallida."

---

## Ejercicio 7

Una empresa está desarrollando un asistente virtual basado en Inteligencia Artificial. Los usuarios introducen consultas de texto, pero estas pueden contener espacios innecesarios, diferencias entre mayúsculas y minúsculas o palabras que deben sustituirse antes de enviarlas al modelo. Esto puede ser un problema.

La consulta recibida que queremos analizar es esta:

"   HOLA, necesito INFORMACIÓN sobre INTELIGENCIA ARTIFICIAL y Machine Learning.   "

Se quiere:
- Eliminar espacios al principio y final
- Todo en minúsculas
- Sustituir INTELIGENCIA ARTIFICIAL por IA
- Saber las longitudes de las cadenas original y final
- Comprobar si aparece machine learning y mostrar la posición donde se encuentra
- Mostrar las dos cadenas, antes de procesar y después de hacer todo esta limpieza

---

## Ejercicio 8

Una empresa está desarrollando un modelo de IA que clasifica imágenes de forma automática.

Para entrenarlo, los trabajadores han etiquetado las imágenes usando palabras clave. Sin embargo, las etiquetas se han introducido regular, en una única cadena con espacios, letras indistintamente en mayúsculas, minúsculas, un desastre.

La cadena recibida es

"  PERRO, Gato, COCHE, perro, PERSONA, gato, ÁRBOL  "

Para poder pasar al entrenamiento del modelo, normalicemos estas etiquetas

Esa normalización debe cumplir:
- Sin espacios al principio o final
- Las etiquetas deben estar en minúsculas
- Sin espacios entre cada una de las etiquetas, nada de ', '
- Obtener una lista de etiquetas
- Saber el número de etiquetas que tenemos
- Saber las veces que aparece "perro"
- Preparar una cadena con todas las etiquetas que cumpla:
    - Separadas por " | "
    - En mayúsculas
- Mostrar tanto la cadena recibida original, las etiquetas tratadas en la lista y la cadena final

---

## Ejercicio 9

Una empresa industrial utiliza un modelo de visión artificial para detectar productos defectuosos. El modelo ha analizado ocho imágenes y ha generado una puntuación de confianza para cada clasificación. Es un valor entre 0 y 1 donde más cerca de 1 indica que es un mejor resultado.

Queremos saber de una serie de datos que nos envían cuántas predicciones pueden aceptarse.

Datos proporcionados:

- Confianzas obtenidas 0.95, 0.82, 0.91, 0.76, 0.98, 0.87, 0.69 y 0.93
- Umbral de confianza 0.85

Desarrolla un programa que analice las prediccioens anteriores:
- Muestra cada predicción con su confianza en porcentaje con dos decimales y so se acepta (pasa el umbral de confianza). En caso negativo indicar que "se requiere comprobación manual"
- Muestra el nº total de predicciones, cuántas aceptadas y cuántas requieren revisión
- Indica cuál es la confianza media recibida, y qué porcentaje han sido aceptadas en esta muestra.

---

## Ejercicio 10

Una empresa utiliza un modelo de IA para analizar una serie de puntuaciones de anomalía. Ojo, si se encuentra una puntuación  crítica (para nosotros que la anomalía sea superior a 0.91), debe mostrar una alerta y detener la búsqueda. Si termina de revisar todas las puntuaciones sin encontrar ninguna crítica mostraremos un mensaje "No hay anomalías críticas".

Las anomalías recibidas son:
- 0.15, 0.32, 0.48, 0.67, 0.82

---

## Ejercicio 11

Queremos hacer una pequeño programa que pida al usuario que introduzca un valor de predicción y devolver con un mensaje por la salida dependiendo de lo siguiente:
- Si el valor es mayor de 0.9 indicar que es una predicción buena
- Si el valor es inferior a 0.9 mostrar que no es muy idónea
- Si se introduce un valor que no está entre 0 y 1, y por tanto no es admisible, usa una excepción personalizada que muestre un mensaje explicando por qué no vale
- Si se mete un tipo de dato no numérico, usar también una excepción para tratarlo con un mensaje que lo explique

---