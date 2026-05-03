import pandas as pd

def calculate_indicators(df, config):
    df['EMA_SHORT'] = df['Close'].ewm(span=config['ema_short']).mean()
    df['EMA_LONG'] = df['Close'].ewm(span=config['ema_long']).mean()

    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(config['rsi_period']).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(config['rsi_period']).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))

    df['VOL_AVG'] = df['Volume'].rolling(10).mean()
    return df


def generate_signal(df):
    latest = df.iloc[-1]
    score = 0
    reasons = []

    if latest['EMA_SHORT'] > latest['EMA_LONG']:
        score += 2
        reasons.append("Uptrend (EMA)")

    if latest['RSI'] < 30:
        score += 2
        reasons.append("Oversold RSI")

    if latest['Volume'] > latest['VOL_AVG']:
        score += 1
        reasons.append("High Volume")

    if score >= 5:
        return "BUY CALL", score, reasons

    if latest['EMA_SHORT'] < latest['EMA_LONG']:
        score += 2
        reasons.append("Downtrend")

    if latest['RSI'] > 70:
        score += 2
        reasons.append("Overbought")

    if score >= 5:
        return "BUY PUT", score, reasons

    return None, score, reasons