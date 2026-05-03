import json
from data import get_data
from strategy import calculate_indicators, generate_signal
from ai_engine import explain_trade
from telegram_bot import send_message, can_send
from news import get_trending_stocks
from logger import logger

with open("config.json") as f:
    config = json.load(f)

signals_cache = []

def run_engine():
    stocks = get_trending_stocks()

    for symbol in stocks:
        try:
            df = get_data(symbol)
            df = calculate_indicators(df, config)

            signal, score, reasons = generate_signal(df)

            if signal and score >= config["min_score"]:
                if not can_send(symbol, config["cooldown_minutes"]):
                    continue

                explanation = explain_trade(symbol, signal, reasons)

                message = f"""
{symbol}
Signal: {signal}
Price: {df['Close'].iloc[-1]}
Score: {score}
Reason: {", ".join(reasons)}

AI: {explanation}
"""

                send_message(message)

                signals_cache.append({
                    "symbol": symbol,
                    "signal": signal,
                    "price": float(df['Close'].iloc[-1]),
                    "score": score,
                    "reason": explanation
                })

        except Exception as e:
            logger.error(f"{symbol} error: {e}")