# Niveau 1 - Image Docker du service web
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir fastapi uvicorn pandas scikit-learn joblib

COPY train_model.py main.py ./
COPY houses.csv* ./

# Le modèle est entraîné pendant le build -> l'image contient regression.joblib
RUN python train_model.py

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
