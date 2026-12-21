import json
from datetime import datetime, timezone

PRICES_FILE = "prices.json"

def load_prices():
    with open(PRICES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_prices(data):
    data["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    with open(PRICES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def fetch_promo_updates(current_items):
    return current_items

if __name__ == "__main__":
    data = load_prices()
    data["items"] = fetch_promo_updates(data["items"])
    save_prices(data)
    print(f"Prices updated: {data['updated_at']}")
