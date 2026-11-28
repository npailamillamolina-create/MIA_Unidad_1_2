# Métodos de Inteligencia Artificial

Universidad Mayor · Unidades 1, 2 y 3

Trabajo académico de clasificación binaria de tumores mamarios sobre 569 observaciones y 10 variables predictoras.

| Unidad | Materiales |
| --- | --- |
| 1 y 2 | [Cuaderno ejecutado](unidades_1_2/Trabajo_IA_U1_U2.ipynb) · [Metodología y resultados](unidades_1_2/README.md) |
| 3 | [Cuaderno ejecutado](unidad_3/Trabajo_IA_U3.ipynb) · [Guion del video](unidad_3/GUION_U3.md) · [Script de predicción](unidad_3/predict.py) · [Modelo y resultados](unidad_3/resultados/) |

Ambos cuadernos usan el mismo [conjunto de datos](datos.csv).

## Ejecutar los cuadernos

Crea un entorno virtual con Python 3.12 y, con el entorno activado, instala las dependencias:

```bash
python -m pip install ipykernel numpy pandas matplotlib seaborn scikit-learn xgboost
```

Para ejecutar el cuaderno de la Unidad 3, instala además PyTorch para CPU:

```bash
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.11.0
```

Abre el cuaderno deseado en VS Code o Jupyter, selecciona el kernel del entorno virtual y ejecuta todas las celdas en orden. El directorio de trabajo puede ser la raíz del repositorio o la carpeta del cuaderno.

## Repetir la predicción por lotes

Desde la raíz del repositorio, con el entorno virtual activado:

```bash
python unidad_3/predict.py unidad_3/resultados/modelo_u3.json \
  unidad_3/resultados/data_inference.csv unidad_3/resultados/predictions.csv
```

La predicción por lotes solo requiere NumPy y pandas. Los resultados corresponden a un ejercicio académico.
