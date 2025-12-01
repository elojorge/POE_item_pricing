"""
Test: Verify correct PoE2 Trade URL format
The issue might be the domain or path structure
"""

import cloudscraper
import json
from urllib.parse import quote

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

league = "Rise of the Abyssal"

print("="*70)
print("TESTING POE2 TRADE URL FORMATS")
print("="*70)

# Test 1: Current format (might be redirecting to PoE1)
print("\n1️⃣ Testing current API endpoint...")
url1 = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"
print(f"   URL: {url1}")

query = {
    "query": {
        "name": "Scold's Bridle",
        "stats": [{"type": "and", "filters": []}]
    },
    "sort": {"price": "asc"}
}

response1 = scraper.post(url1, json=query, timeout=30)
print(f"   Status: {response1.status_code}")

if response1.status_code == 200:
    data = response1.json()
    search_id = data.get('id')
    print(f"   Search ID: {search_id}")
    
    # Test different URL formats
    url_formats = [
        f"https://www.pathofexile.com/trade2/search/poe2/{quote(league)}/{search_id}",
        f"https://www.pathofexile.com/trade/search/poe2/{quote(league)}/{search_id}",
        f"https://poe2.pathofexile.com/trade/search/{quote(league)}/{search_id}",
    ]
    
    print(f"\n2️⃣ Possible correct URL formats:")
    for i, url in enumerate(url_formats, 1):
        print(f"\n   Option {i}:")
        print(f"   {url}")

print("\n" + "="*70)
print("MANUAL CHECK REQUIRED")
print("="*70)
print("Please check which URL works in browser:")
print("1. Open https://www.pathofexile.com/trade2 manually")
print("2. Check if it redirects to PoE1 or shows PoE2 trade")
print("3. Look at the actual URL structure in browser")
print("="*70)
