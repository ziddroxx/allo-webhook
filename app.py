from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Variables d'environnement (plus sécurisé que de les mettre en dur)
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

@app.route("/allo-webhook", methods=["POST"])
def allo_webhook():
    data = request.json
    print("Données reçues :", data)

    # Exemple : récupérer le numéro appelant (selon la structure envoyée par Allô)
    numero = data.get("from", "Numéro inconnu")

    # Envoyer le message sur Telegram
    message = f"📞 Nouvel appel entrant : {numero}"
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, json=payload)

    return {"status": "ok"}
