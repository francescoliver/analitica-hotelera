# Cancelaciones y gasto en hotelería

[Ver ficha en el portfolio](https://francescoliver.github.io/hoteleria.html)

Dos decisiones antes del check-in: a qué reservas pedir confirmación y a qué huéspedes priorizar para una oferta de servicios.

## Pregunta de negocio

¿Cómo actuar antes de que el huésped llegue?

El ejercicio parte de 3.500 reservas únicas tras eliminar duplicados. Para cada modelo elegí las variables que se podían conocer antes del check-in.

## Método

1. Comparar umbrales de regresión logística según las detecciones y las falsas alarmas.
2. Entrenar XGBoost con las reservas efectivas, conservando el gasto de cero euros.
3. Ordenar por gasto estimado y simular el envío de ofertas al 20 % priorizado.

## Resultados

El MAE del gasto pasó de 213,85 € al usar la mediana a 66,13 € con XGBoost. En cancelaciones, bajar el umbral de 0,50 a 0,40 detectó 31 casos adicionales y generó 38 falsas alarmas más.

## Aplicación y alcance

Usaría el riesgo de cancelación para priorizar confirmaciones y el gasto estimado para segmentar campañas. Validaría el umbral de cancelaciones en otra muestra antes de adoptarlo.

## Archivos

- [Métricas de los modelos](archivos/evaluacion-hoteleria.csv)
- [Código de análisis](analisis.py)
- `python analisis.py RUTA_DEL_EXCEL` reproduce la preparación y el modelo de gasto con el Excel del ejercicio. Requiere pandas, openpyxl, scikit-learn y XGBoost.
