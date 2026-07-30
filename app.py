import os
from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "8934450231:AAFH6ZCf6J9mnd4VBE0sgHjplV62Eqasuno"
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"


@app.route("/", methods=["GET"])
def home():
  return "Bot is running successfully!", 200


@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
  json_data = request.get_json()

  if "message" in json_data:
    chat_id = json_data["message"]["chat"]["id"]
    text = json_data["message"].get("text", "")

    reply_text = f"أهلاً بك في متجري! لقد استلمت رسالتك وتقول: {text}"

    payload = {"chat_id": chat_id, "text": reply_text}
    requests.post(TELEGRAM_API_URL, json=payload)

  return "OK", 200


if __name__ == "__main__":
  app.run()
