"""Fetch today's metal prices and write rates.json for the website.

Runs every day from .github/workflows/update-rates.yml. Standard library only.
Spot prices (USD per troy ounce) come from gold-api.com and USD->INR from
open.er-api.com. Both are free and need no key.

India's retail rate is higher than the world spot price because of import duty,
GST and the local market premium. PREMIUM turns spot into the Indian rate.
It was set on 24 Dec 2026 so the result matched published Indian rates
(24K Rs 12,612/g, silver Rs 160/g). If your local rate drifts, adjust it here.
"""
import json, sys, urllib.request
from datetime import datetime, timedelta, timezone

PREMIUM = {"gold": 1.159, "silver": 1.268, "platinum": 1.19}
TROY_OZ_G = 31.1035
OUT = "rates.json"
MAX_JUMP = 0.20  # refuse a change of more than 20% in one day (likely bad data)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "rates-updater/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def main():
    inr = float(get("https://open.er-api.com/v6/latest/USD")["rates"]["INR"])
    spot = {k: float(get(f"https://api.gold-api.com/price/{s}")["price"])
            for k, s in (("gold", "XAU"), ("silver", "XAG"), ("platinum", "XPT"))}
    per_g = {k: v * inr / TROY_OZ_G * PREMIUM[k] for k, v in spot.items()}
    ist = datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)
    new = {
        "date": ist.strftime("%d %b %Y").lstrip("0"),
        "updated": ist.strftime("%Y-%m-%d %H:%M IST"),
        "gold24": round(per_g["gold"]),
        "gold22": round(per_g["gold"] * 0.916),
        "gold18": round(per_g["gold"] * 0.75),
        "silver": round(per_g["silver"]),
        "platinum": round(per_g["platinum"]),
        "source": "World spot price converted to INR with Indian duty and GST",
    }
    try:
        old = json.load(open(OUT, encoding="utf-8"))
    except (OSError, ValueError):
        old = {}
    for k in ("gold24", "silver", "platinum"):
        if old.get(k) and abs(new[k] - old[k]) / old[k] > MAX_JUMP:
            sys.exit(f"{k} moved from {old[k]} to {new[k]}: too large, keeping old rates")
    json.dump(new, open(OUT, "w", encoding="utf-8"), indent=2)
    print(json.dumps(new, indent=2))

if __name__ == "__main__":
    main()
