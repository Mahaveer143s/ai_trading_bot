import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def explain_trade(symbol, signal, reasons):
    prompt = f"""
    Explain this trade in simple terms:
    Stock: {symbol}
    Signal: {signal}
    Reasons: {reasons}
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except:
        return "AI explanation unavailable"