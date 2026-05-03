import yfinance as yf
import pandas as pd

def get_data(symbol):
    df = yf.download(symbol, interval="5m", period="1d")
    df.dropna(inplace=True)
    return df