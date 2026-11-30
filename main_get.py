"""
Niveau 0 - Étape 1 (préambule) : un endpoint GET /predict qui renvoie {"y_pred": 2}.
Lancer :  uvicorn main_get:app --reload
Tester :  http://127.0.0.1:8000/predict
"""
from fastapi import FastAPI

app = FastAPI()


@app.get("/predict")
def predict():
    return {"y_pred": 2}
