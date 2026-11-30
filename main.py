"""
Niveau 0 - Étapes 3 et 4 : endpoint POST /predict qui reçoit les features
et renvoie la prédiction du modèle de prix des maisons.

Lancer en local :    uvicorn main:app --reload
Sur une VM :         uvicorn main:app --host 0.0.0.0 --port 8001
Doc interactive :    http://127.0.0.1:8000/docs
"""
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API prédiction prix maison")

# Chargement du modèle une seule fois, au démarrage
model = joblib.load("regression.joblib")


# Format attendu du payload JSON
class House(BaseModel):
    size: float
    nb_rooms: int
    garden: int  # 0 ou 1


@app.get("/")
def home():
    return {"message": "API OK. Envoie un POST sur /predict"}


@app.post("/predict")
def predict(house: House):
    X = pd.DataFrame([[house.size, house.nb_rooms, house.garden]],
                     columns=["size", "nb_rooms", "garden"])
    y_pred = model.predict(X)[0]
    return {"y_pred": round(float(y_pred), 2)}
