import requests
import os
from datetime import datetime, timedelta

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

last_sent = {}

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})


def can_send(symbol, cooldown):
    now = datetime.now()
    if symbol in last_sent:
        if now - last_sent[symbol] < timedelta(minutes=cooldown):
            return False
    last_sent[symbol] = now
    return True