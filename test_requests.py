"""
Niveau 0 - Étapes 2 et 5 : tester le serveur avec la bibliothèque requests.
Lancer (serveur démarré) :  python3 test_requests.py
Sur une autre machine :     python3 test_requests.py http://IP:PORT
"""
import sys
import requests

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"

payload = {"size": 120, "nb_rooms": 3, "garden": 1}
r = requests.post(f"{URL}/predict", json=payload)
print("Statut :", r.status_code)
print("Réponse :", r.json())
