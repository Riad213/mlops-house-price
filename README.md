# Mini-projet : modèle ML dans un service web

API FastAPI qui prédit le prix d'une maison (taille, nombre de chambres, jardin),
packagée avec Docker et déployée automatiquement par GitHub Actions.

## Lancer en local
```bash
pip install -r requirements.txt
python train_model.py              # crée regression.joblib
streamlit run model_app.py         # app Streamlit
uvicorn main:app --reload          # API sur http://127.0.0.1:8000/docs
python test_requests.py            # test avec requests
```

## Docker
```bash
docker build -t house-price-api .
docker run -d -p 8000:8000 house-price-api
```

## Exemple de requête
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"size": 120, "nb_rooms": 3, "garden": 1}'
```

## CI/CD
`.github/workflows/ci-cd.yml` : à chaque push sur `main`, l'image est construite et poussée
sur Docker Hub, puis déployée sur la VM. Les identifiants sont stockés dans les secrets GitHub.
