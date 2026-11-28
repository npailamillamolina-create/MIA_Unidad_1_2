# Métodos de Inteligencia Artificial

**Ingeniería Industrial · Universidad Mayor**

**Trabajo de las Unidades 1, 2 y 3**

## Presentación del trabajo

Como estudiantes de Ingeniería Industrial, quisimos entender cómo justificar la elección de un modelo cuando los errores de clasificación tienen consecuencias distintas. Para ello, trabajamos con 569 registros de tumores mamarios, 10 variables predictoras y la variable objetivo `Diagnosis`. El valor 0 corresponde a un tumor benigno y el 1 a uno maligno. [Conjunto de datos](datos.csv)

## Unidades 1 y 2 · Comparación de modelos

Exploramos los datos y comparamos la regresión logística regularizada, Random Forest, XGBoost y una red neuronal simple. Optimizamos sus hiperparámetros con validación cruzada estratificada y revisamos el F1, el AUC-ROC y las matrices de confusión. También consideramos la sensibilidad, porque confundir un caso maligno con uno benigno tiene un costo distinto al del error inverso. En esta etapa seleccionamos la regresión logística L2 por su desempeño y facilidad de interpretación. [Cuaderno](unidades_1_2/Trabajo_IA_U1_U2.ipynb) · [Metodología y resultados](unidades_1_2/README.md)

## Unidad 3 · Generalización y uso del modelo

Retomamos la red neuronal de la Unidad 2 para estudiar cómo cambia su desempeño con distintas formas de regularización y normalización. Las curvas mostraron señales de sobreajuste en las últimas épocas. En validación, la menor pérdida media se obtuvo con regularización L2 de 0,01 y escalado de las variables de entrada. La parada temprana terminó en la época 128 y recuperó los pesos de la 109. En nuestra partición de prueba, el entrenamiento de 250 épocas obtuvo un F1 mayor (0,8302 frente a 0,8000). [Cuaderno](unidad_3/Trabajo_IA_U3.ipynb)

Reservamos el 10 % de los datos para demostrar la predicción por lotes. El script procesó 57 registros y generó una probabilidad por cada ID. Cerramos el ejercicio comprobando que el modelo guardado podía usarse con un archivo de entrada sin volver a entrenarlo. [Script de predicción](unidad_3/predict.py) · [Predicciones](unidad_3/resultados/predictions.csv)

### Archivos de la predicción por lotes

| Archivo | Contenido y uso |
| --- | --- |
| [data_inference.csv](unidad_3/resultados/data_inference.csv) | Identificadores y variables de los 57 registros reservados. Es la entrada del script. |
| [modelo_u3.json](unidad_3/resultados/modelo_u3.json) | Pesos de la red, orden de las variables y parámetros de escalado. El script lo carga para predecir sin volver a entrenar. |
| [predictions.csv](unidad_3/resultados/predictions.csv) | Salida del script con el ID y la probabilidad estimada de malignidad de cada registro. |
| [metricas_batch.json](unidad_3/resultados/metricas_batch.json) | Registro de la evaluación del lote. Resume cuántas filas se procesaron y métricas como exactitud, F1 y AUC-ROC. Sirve para consultar los resultados y es opcional para ejecutar el script. |

## Instrucciones de ejecución

1. Clonar o descargar el repositorio y abrirlo en VS Code o Jupyter.
2. Crear y activar un entorno virtual con Python 3.12 e instalar las dependencias.

   ```bash
   python -m pip install ipykernel numpy pandas matplotlib seaborn scikit-learn xgboost
   ```

3. Para la Unidad 3, instalar también PyTorch para CPU.

   ```bash
   python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.11.0
   ```

4. Abrir el cuaderno, seleccionar el kernel del entorno virtual y ejecutar todas las celdas en orden.

Para repetir solo la predicción por lotes, ejecutar desde la raíz del repositorio con NumPy y pandas instalados.

```bash
python unidad_3/predict.py unidad_3/resultados/modelo_u3.json \
  unidad_3/resultados/data_inference.csv unidad_3/resultados/predictions.csv
```

## Alcance

Los resultados corresponden a un ejercicio académico y describen el desempeño en las particiones evaluadas. Una aplicación clínica requeriría validaciones adicionales.
