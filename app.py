from flask import Flask, render_template
import schedule
import time
from engine import run_engine
from telegram_bot import send_message
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def index():
    from engine import signals_cache
    return render_template("index.html", signals=signals_cache)


def start_bot():
    send_message("AI Trading Bot Started")


schedule.every().day.at("09:00").do(start_bot)
schedule.every(5).minutes.do(run_engine)


if __name__ == "__main__":
    import threading

    def run_scheduler():
        while True:
            schedule.run_pending()
            time.sleep(1)

    threading.Thread(target=run_scheduler).start()
    app.run(host="0.0.0.0", port=5000)