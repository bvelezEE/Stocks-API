from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
import json
import yfinance as yf
import requests

app = FastAPI(title="Stocks + Crypto Watchlist")

# Define frontend path
frontend_path = Path(__file__).parent.parent / "frontend"
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Serve frontend
@app.get("/")
def serve_frontend():
    return FileResponse(frontend_path / "index.html")

WATCHLIST_FILE = Path(__file__).parent.parent / "watchlist.json"

def get_watchlist():
    if WATCHLIST_FILE.exists():
        with open(WATCHLIST_FILE) as f:
            return json.load(f)
    return []

def fetch_stock(symbols):
    result = {}
    for symbol in symbols:
        # Crypto symbols
        if symbol.upper() in ["DOGE", "BTC", "ETH"]:
            try:
                r = requests.get(
                    f"https://api.coingecko.com/api/v3/simple/price?ids={symbol.lower()}&vs_currencies=usd&include_24hr_change=true"
                )
                data = r.json()
                price = data[symbol.lower()]["usd"]
                change = data[symbol.lower()]["usd_24h_change"]
                result[symbol] = {
                    "longName": symbol.upper(),
                    "exchange": "CRYPTO",
                    "regularMarketPrice": round(price, 8 if symbol=="DOGE" else 2),
                    "regularMarketChange": round(change, 8 if symbol=="DOGE" else 2),
                    "regularMarketChangePercent": round(change, 2),
                    "fiftyTwoWeekHigh": data[symbol.lower()]["usd"],
                    "fiftyTwoWeekLow": data[symbol.lower()]["usd"],
                }
            except:
                result[symbol] = {
                    "longName": symbol.upper(),
                    "exchange": "CRYPTO",
                    "regularMarketPrice": 0,
                    "regularMarketChange": 0,
                    "regularMarketChangePercent": 0,
                    "fiftyTwoWeekHigh": None,
                    "fiftyTwoWeekLow": None
                }
        else:
            # Stocks / ETFs
            try:
                ticker = yf.Ticker(symbol)
                info = ticker.info
                result[symbol] = {
                    "longName": info.get("longName", symbol),
                    "exchange": info.get("exchange", "-"),
                    "regularMarketPrice": info.get("regularMarketPrice") or 0,
                    "regularMarketChange": info.get("regularMarketChange") or 0,
                    "regularMarketChangePercent": info.get("regularMarketChangePercent") or 0,
                    "fiftyTwoWeekHigh": info.get("fiftyTwoWeekHigh") or 0,
                    "fiftyTwoWeekLow": info.get("fiftyTwoWeekLow") or 0
                }
            except:
                result[symbol] = {
                    "longName": symbol,
                    "exchange": "-",
                    "regularMarketPrice": 0,
                    "regularMarketChange": 0,
                    "regularMarketChangePercent": 0,
                    "fiftyTwoWeekHigh": 0,
                    "fiftyTwoWeekLow": 0
                }
    return result

@app.get("/stocks")
def get_stocks():
    symbols = get_watchlist()
    return fetch_stock(symbols)








