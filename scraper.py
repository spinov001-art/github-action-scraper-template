"""Example scraper — customize for your data source."""
import requests
import json
from datetime import datetime
import os

def scrape():
    data = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids": "bitcoin,ethereum", "vs_currencies": "usd"}
    ).json()
    
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "bitcoin_usd": data["bitcoin"]["usd"],
        "ethereum_usd": data["ethereum"]["usd"],
    }
    
    os.makedirs("data", exist_ok=True)
    filepath = "data/prices.json"
    
    try:
        with open(filepath, "r") as f:
            history = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []
    
    history.append(entry)
    
    with open(filepath, "w") as f:
        json.dump(history, f, indent=2)
    
    print(f"BTC: ${entry['bitcoin_usd']:,} | ETH: ${entry['ethereum_usd']:,}")

if __name__ == "__main__":
    scrape()
