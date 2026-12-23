import json
import os
from datetime import datetime, timezone

DATA_FILE = "prices.json"


def load_data(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(path: str, data: dict) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def sync_pack_prices(data: dict) -> None:
    """Keep packPrices in sync with prices (defaulting to Biedronka price)."""
    prices = data.get("prices", {})
    pack_prices = data.get("packPrices", {})
    for key, info in prices.items():
        if isinstance(info, dict) and "biedronka" in info:
            pack_prices[key] = round(float(info["biedronka"]), 2)
    data["packPrices"] = pack_prices


def prune_expired_promos(data: dict, today_iso: str) -> None:
    """Drop promos whose validUntil date is earlier than today."""
    promos = data.get("promos", [])
    data["promos"] = [
        p for p in promos
        if not p.get("validUntil") or str(p["validUntil"]) >= today_iso
    ]


def main() -> None:
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"Missing {DATA_FILE} in repository root")

    data = load_data(DATA_FILE)
    today_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    sync_pack_prices(data)
    prune_expired_promos(data, today_iso)
    data["updatedAt"] = today_iso

    save_data(DATA_FILE, data)
    print(f"Updated {DATA_FILE}: {len(data.get('prices', {}))} items, {len(data.get('promos', []))} active promos (updatedAt={today_iso})")


if __name__ == "__main__":
    main()