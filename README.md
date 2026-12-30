# Cancelaciones y gasto en hotelería

**Dos decisiones antes del check-in: qué reservas confirmar y a quién ofrecer servicios adicionales**  
Caso académico · 3.500 reservas únicas · Python, pandas, scikit-learn y XGBoost

El equipo del hotel dispone de información de la reserva antes de la llegada. El análisis utiliza esas señales para estimar el riesgo de cancelación o no-show y, por separado, el gasto extra esperado si la estancia se realiza.

[Ver la ficha en el portfolio](https://francescoliver.github.io/hoteleria.html)

## Resultados

### Cancelaciones y no-shows

Comparé los umbrales de la regresión logística con el de 0,50 como referencia. Las cifras muestran el cambio en el mismo conjunto de prueba.

| Umbral | Variación en casos detectados | Variación en falsas alarmas | Variación en alertas totales |
| ---: | ---: | ---: | ---: |
| 0,40 | **+31** | +38 | +69 |
| 0,50 | 0 | 0 | 0 |
| 0,60 | −22 | **−23** | −45 |

Usaría **0,40** como candidato para una campaña de confirmación de bajo coste. Detecta 31 casos adicionales a cambio de 38 avisos a reservas que finalmente se hicieron efectivas. Validaría ese intercambio en otra muestra antes de fijar el umbral.

### Gasto extra

| Modelo | MAE en prueba | Lectura |
| :--- | ---: | :--- |
| Predecir la mediana de entrenamiento | 213,85 € | Referencia que asigna el mismo importe a cada estancia. |
| **XGBoost** | **66,13 €** | Error absoluto medio por estancia efectiva en la muestra de prueba. |

XGBoost redujo el MAE un **69,1 %** respecto a la referencia. Para una campaña de venta adicional, ordené por gasto estimado y planteé contactar al **20 %** con mayor puntuación. El resultado mide capacidad de estimación del gasto. Para saber cuánto gasto adicional induce una oferta, haría falta probar la campaña con un grupo de control.

## Cómo se construyó

1. **Preparación.** Eliminé duplicados, unifiqué categorías y traté las antelaciones de reserva negativas como faltantes. Seleccioné datos disponibles antes del check-in, como canal, segmento, antelación e historial previo.
2. **Cancelaciones.** Entrené una regresión logística con las reservas históricas y agrupé cancelación y no-show en la clase de interés. Comparé los tres umbrales mediante sus matrices de confusión.
3. **Gasto.** Entrené XGBoost solo con estancias efectivas y gasto observado, incluidos los importes de cero euros. Reservé un 20 % para prueba, calculé las medianas de imputación con entrenamiento y comparé el modelo con una predicción constante basada en la mediana.
4. **Aplicación.** Las puntuaciones de cancelación sirven para priorizar confirmaciones. Las de gasto ordenan las reservas por el consumo esperado si el huésped llega.

## Archivos del proyecto

| Archivo | Qué contiene |
| :--- | :--- |
| [Métricas de evaluación (CSV)](archivos/evaluacion-hoteleria.csv) | MAE de los modelos de gasto y efecto de bajar el umbral de 0,50 a 0,40. |
| [Script de gasto en Python](analisis.py) | Preparación, entrenamiento y evaluación del modelo de gasto. |

Con el Excel original del ejercicio y su hoja `Datos_Reservas`, el modelo de gasto se puede reproducir con pandas, openpyxl, scikit-learn y XGBoost.

```bash
python analisis.py "RUTA_DEL_EXCEL"
```
