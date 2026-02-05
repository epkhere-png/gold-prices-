
import requests
import json
import os
from datetime import datetime, timedelta

# Use the key you set in GitHub Secrets
API_KEY = os.environ.get("GOLD_API_KEY", "PASTE_YOUR_KEY_HERE_FOR_LOCAL_TEST")

def get_india_prices():
    # Fetching 24K Gold in INR
    url = "https://www.goldapi.io/api/XAU/INR"
    headers = {"x-access-token": API_KEY, "Content-Type": "application/json"}
    
    response = requests.get(url, headers=headers).json()
    
    # MATH: (Price per Ounce / 31.1035) * 1.15 (Indian Taxes/Duty)
    # Today's Expected: ~15,944 INR per gram
    price_24k = (response['price'] / 31.1035) * 1.15
    
    # Calculate Purities
    price_22k = price_24k * 0.9167
    price_18k = price_24k * 0.7500
    
    # Fetch Silver in INR
    silver_url = "https://www.goldapi.io/api/XAG/INR"
    s_response = requests.get(silver_url, headers=headers).json()
    price_silver = (s_response['price'] / 31.1035) * 1.15

    return {
        "date": (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d"),
        "time": (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime("%H:%M"),
        "gold_24": round(price_24k, 2),
        "gold_22": round(price_22k, 2),
        "gold_18": round(price_18k, 2),
        "silver": round(price_silver, 2)
    }

# Execute and Update JSON
new_entry = get_india_prices()

with open("prices.json", "r") as f:
    data = json.load(f)

data.append(new_entry)
data = data[-100:] # Keep last 100 entries

with open("prices.json", "w") as f:
    json.dump(data, f, indent=2)