"""
Exercice 3 - Utiliser le modèle dans Streamlit.
Lancer :  streamlit run model_app.py
"""
import streamlit as st
import joblib
import pandas as pd

# Chargement du modèle
model = joblib.load("regression.joblib")

st.title("🏠 Prédiction du prix d'une maison")

# Trois champs de formulaire
size = st.number_input("Taille (m²)", min_value=10, max_value=1000, value=100)
nb_rooms = st.number_input("Nombre de chambres", min_value=0, max_value=20, value=3)
garden = st.number_input("Jardin (0 = non, 1 = oui)", min_value=0, max_value=1, value=0)

# Prédiction
X = pd.DataFrame([[size, nb_rooms, garden]], columns=["size", "nb_rooms", "garden"])
prediction = model.predict(X)[0]

st.write(f"Prix prédit : **{prediction:,.0f} €**")
