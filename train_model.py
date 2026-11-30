"""
Entraîne un modèle de régression qui prédit le prix d'une maison
à partir de : size (m²), nb_rooms (nombre de chambres), garden (0 ou 1).
Sauvegarde le modèle dans regression.joblib.

Si tu as les fichiers train_model.py et houses.csv du formateur, utilise-les à la place.
Sinon, ce script génère un houses.csv d'exemple.
"""
import os
import numpy as np
import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

CSV = "houses.csv"

if not os.path.exists(CSV):
    rng = np.random.default_rng(0)
    n = 500
    size = rng.integers(20, 250, n)
    nb_rooms = rng.integers(1, 7, n)
    garden = rng.integers(0, 2, n)
    price = 2500 * size + 15000 * nb_rooms + 30000 * garden + 40000 + rng.normal(0, 15000, n)
    pd.DataFrame({"size": size, "nb_rooms": nb_rooms, "garden": garden, "price": price.round(0)}).to_csv(CSV, index=False)
    print(f"{CSV} généré (données d'exemple)")

df = pd.read_csv(CSV)
X = df[["size", "nb_rooms", "garden"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "regression.joblib")
print("Modèle sauvegardé dans regression.joblib")
