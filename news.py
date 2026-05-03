import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_trending_stocks():
    prompt = "Give 5 trending NSE stocks today in format: SYMBOL.NS"

    try:
        model = genai.GenerativeModel("gemini-pro")
        res = model.generate_content(prompt)
        stocks = res.text.split()
        return stocks
    except:
        return ["RELIANCE.NS", "TCS.NS"]