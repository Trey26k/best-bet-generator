import requests
import json
from datetime import datetime
import time

# ================== CONFIG ==================
ODDS_API_KEY = "63bb6aeff9ed7ee1e9366eb95f2cebbb"   # ← Put your key here

print("🚀 Best Bet Generator Started - ", datetime.now().strftime("%Y-%m-%d %H:%M"))

def fetch_covers_consensus():
    try:
        url = "https://contests.covers.com/consensus/topconsensus/all"
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(url, headers=headers, timeout=15)
        return response.text[:20000]  # Raw HTML/Text
    except:
        return "Failed to fetch Covers"

def fetch_odds():
    try:
        url = f"https://api.the-odds-api.com/v4/sports/?apiKey={ODDS_API_KEY}"
        response = requests.get(url)
        return response.json()
    except:
        return []

def main():
    print("📊 Fetching data...")
    
    covers_data = fetch_covers_consensus()
    odds_data = fetch_odds()

    print("✅ Data collection complete.\n")

    # Master Prompt for Grok / Claude
    prompt = f"""You are an elite sports betting analyst.

**Date:** {datetime.now().strftime('%Y-%m-%d')}

**Task:** Find the SINGLE Best Bet of the Day with odds between -120 and +120.

**Available Sports:** MLB, MLS, NBA, UFC, NFL, NCAAF

**Data Sources:**
1. Covers Consensus: {covers_data[:12000]}
2. Odds API Sports: {json.dumps(odds_data[:10], indent=2)}

**Output ONLY valid JSON:**
{{
  "sport": "NBA",
  "matchup": "Team A vs Team B",
  "recommended_bet": "Team A -3.5",
  "odds": "-110",
  "confidence": 67,
  "reasoning": ["Reason 1", "Reason 2", "Reason 3"]
}}
"""

    print("="*90)
    print("COPY THIS PROMPT AND PASTE IT TO GROK:")
    print("="*90)
    print(prompt)
    print("\nAfter Grok gives you the JSON, paste it into your Google Sheet and push.")

if __name__ == "__main__":
    main()
