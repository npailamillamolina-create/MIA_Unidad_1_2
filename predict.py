"""Genera predicciones por lote con el artefacto de la Unidad 3."""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd


def predict(model_path, input_path, output_path):
    model = json.loads(Path(model_path).read_text(encoding="utf-8"))
    if model["format_version"] != 1:
        raise ValueError("Versión de artefacto incompatible.")
    data = pd.read_csv(input_path, dtype={"ID": "string"})
    if data.empty or data["ID"].isna().any() or not data["ID"].is_unique:
        raise ValueError("Se requieren filas con ID únicos y no vacíos.")
    x = data[model["features"]].to_numpy(dtype=np.float64)
    if not np.isfinite(x).all():
        raise ValueError("Los predictores deben ser números finitos.")
    x = (x - model["mean"]) / model["scale"]
    hidden = np.maximum(0, x @ np.asarray(model["hidden_weight"]).T + model["hidden_bias"])
    logits = hidden @ np.asarray(model["output_weight"]) + model["output_bias"]
    probabilities = np.exp(-np.logaddexp(0, -logits))
    pd.DataFrame({"ID": data["ID"], "probabilidad": probabilities}).to_csv(
        output_path, index=False
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modelo", type=Path)
    parser.add_argument("entrada", type=Path)
    parser.add_argument("salida", type=Path)
    args = parser.parse_args()
    predict(args.modelo, args.entrada, args.salida)
