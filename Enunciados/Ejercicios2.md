# Ejercicios avanzados unidad didáctica 2

## Ejercicio 1

Una empresa especializada en IA ha desarrollado un modelo capaz de detectar posibles operaciones fraudulentas en transacciones bancarias.

Cada vez que el modelo analiza una operación, devuelve un valor decimal comprendido entre 0 y 1, que representa la probabilidad estimada de que la operación sea fraudulenta.

Antes de integrar el modelo en la aplicación bancaria, el equipo de desarrollo necesita implementar un pequeño programa que permita introducir varias predicciones, validar sus valores y obtener un resumen de los resultados.

El departamento de seguridad ha establecido los siguientes criterios para los valores de predicción y cómo clasificarlos:
- Inferior a 0.30 -> Riesgo bajo
- Desde 0.30 hasta menos de 0.70 -> Riesgo medio
- Desde 0.70 hasta menos de 0.90 -> Riesgo alto
- Desde 0.90 hasta 1 -> Riesgo crítico

Desarrolla un programa que cumpla los siguientes requisitos:
1. Solicite al usuario cuántas operaciones bancarias desea analizar. El número debe ser un entero positivo.
2. Para cada operación, solicite un identificador y el valor de predicción generado por el modelo.
3. Compruebe que el valor introducido es numérico y está comprendido entre 0 y 1, ambos inclusive.
4. Si el valor introducido no es válido, muestre un mensaje explicativo y permita volver a introducirlo sin perder la operación actual.
5. Clasifique cada operación según los niveles de riesgo establecidos.
6. Muestre para cada operación su identificador, la predicción y el nivel de riesgo.
7. Lleve un recuento del número de operaciones de cada nivel de riesgo.
8. Calcule la predicción media de todas las operaciones analizadas.
9. Identifique la operación que ha obtenido la predicción más elevada.
10. Al finalizar, muestre un informe con los siguientes datos:
    - Número total de operaciones analizadas.
    - Número de operaciones de riesgo bajo, medio, alto y crítico.
    - Predicción media, expresada con dos decimales.
    - Identificador y valor de la operación con mayor riesgo.
    - Porcentaje de operaciones clasificadas con riesgo alto o crítico.

**Ejemplo de datos introducidos**
Nº operaciones: 2

Operación 1:
ID OP001
Predicción 0.15

Operación 2:
ID OP002
Predicción 0.85
