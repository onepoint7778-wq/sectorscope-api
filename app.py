from flask import Flask, jsonify
from flask_cors import CORS
import yfinance as yf

app = Flask(__name__)
CORS(app)

@app.route("/data/<path:symbol>")
def get_data(symbol):
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="6mo", interval="1wk")
        if hist.empty:
            return jsonify({"error": "No data"}), 404
        closes = [round(float(x), 2) for x in hist["Close"].dropna().tolist()]
        return jsonify({"symbol": symbol, "closes": closes})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "SectorScope API running!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
