# Guion para el video de la Unidad 3

Duración prevista de 12 minutos y 30 segundos. Usar los títulos de la ficha en pantalla y mostrar las salidas del cuaderno ejecutado. Completar la portada con los nombres reales. Repartir los bloques entre los 3 a 5 integrantes para que todos expliquen al menos una parte.

| Tiempo | Título | Qué mostrar y explicar |
| --- | --- | --- |
| 0:00–2:30 | Punto 1 | Presentar el objetivo y la red de la Unidad 2. Mostrar la división estratificada, el lote reservado y las curvas. Explicar el diagnóstico a partir de la pérdida y la brecha entre entrenamiento y validación. |
| 2:30–4:30 | Punto 2 | Mostrar la tabla de regularización. Explicar cómo se aplican L1, L2 y Dropout y qué variante se seleccionó según la pérdida media. |
| 4:30–6:45 | Punto 3 | Mostrar las cuatro configuraciones de normalización. Comparar la pérdida final, las épocas para alcanzar el 95 % de la mejora y las medidas de estabilidad. |
| 6:45–8:30 | Punto 4 | Mostrar la época de parada y la época restaurada. Explicar la paciencia y comparar las métricas de prueba con las del entrenamiento a 250 épocas. |
| 8:30–9:45 | Punto 5 | Mostrar `modelo_u3.json`. Identificar el orden de columnas, el escalado, los pesos y los metadatos. |
| 9:45–11:30 | Punto 6 | Mostrar la invocación de `predict.py`, las primeras filas de `predictions.csv` y las métricas registradas para el lote. |
| 11:30–12:30 | Conclusión | Resumir lo observado sobre generalización, estabilidad y portabilidad. Mencionar el tamaño de las particiones como limitación. |

Entregar el cuaderno ejecutado y el video MP4 en el Campus Virtual. Para correr el cuaderno en otro entorno, tener `datos.csv` junto al cuaderno e instalar las dependencias indicadas al inicio.

Para repetir la demostración del Punto 6 desde la raíz del repositorio, después de ejecutar el cuaderno:

```bash
.venv/bin/python unidad_3/predict.py unidad_3/resultados/modelo_u3.json \
  unidad_3/resultados/data_inference.csv unidad_3/resultados/predictions.csv
```
