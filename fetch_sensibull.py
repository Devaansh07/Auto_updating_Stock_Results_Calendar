import os
import json
import requests
from datetime import datetime

print("🚀 Script started")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "..", "frontend", "stock_results.json")

URL = "https://oxide.sensibull.com/v1/compute/market_stock_events" 

payload = {
    "sectors": [],
    "event_types": [],
    "liquid_only": False,
    "from_date": "2025-12-30",
    "to_date": "2026-02-19"
}

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json;charset=UTF-8",
    "Origin": "https://web.sensibull.com",
    "Referer": "https://web.sensibull.com/"
}

print("🌐 Sending request...")

response = requests.post(
    URL,
    data=json.dumps(payload),
    headers=headers,
    timeout=20
)

print("📡 Status:", response.status_code)

if response.status_code != 200:
    print("❌ Request failed")
    print(response.text)
    raise SystemExit

data = response.json()
events = data["payload"]["data"]

print("📊 Total events received:", len(events))

final_data = []

for e in events:
    if e["event_type"] in ["stock_results", "stock_split"]:
        final_data.append({
            "date": datetime.strptime(e["date"], "%Y-%m-%d").strftime("%d-%m-%Y"),
            "company": f'{e["stock_name"]} ({e["trading_symbol"]})',
            "script": e["trading_symbol"],
            "event": "Stock Results" if e["event_type"] == "stock_results" else "Split",
            "details": e["description"]
        })


print("✅ Stock results filtered:", len(final_data))

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(final_data, f, indent=2)

print("🎉 stock_results.json written at:")
print(OUTPUT_FILE)
