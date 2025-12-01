"""
Final test: Maybe the name search is not working as expected?
Let's try without name filter, just rarity
"""

import cloudscraper
import json
from urllib.parse import quote

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

league = "Rise of the Abyssal"
search_url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"

print("="*70)
print("FINAL DIAGNOSIS")
print("="*70)

# Test 1: Empty search (all items)
print("\n1️⃣ Test: Empty search (baseline)")
query1 = {
    "query": {
        "stats": [{"type": "and", "filters": []}]
    },
    "sort": {"price": "asc"}
}

resp1 = scraper.post(search_url, json=query1, timeout=30)
if resp1.status_code == 200:
    total1 = resp1.json().get('total')
    print(f"   Total items in league: {total1}")

# Test 2: Only unique items
print("\n2️⃣ Test: Only unique rarity filter")
query2 = {
    "query": {
        "stats": [{"type": "and", "filters": []}],
        "filters": {
            "type_filters": {
                "filters": {
                    "rarity": {"option": "unique"}
                }
            }
        }
    },
    "sort": {"price": "asc"}
}

resp2 = scraper.post(search_url, json=query2, timeout=30)
if resp2.status_code == 200:
    total2 = resp2.json().get('total')
    print(f"   Total unique items: {total2}")

# Test 3: Name field test (maybe it's searching description too?)
print("\n3️⃣ Test: Name = 'Scold's Bridle' (no rarity)")
query3 = {
    "query": {
        "name": "Scold's Bridle",
        "stats": [{"type": "and", "filters": []}]
    },
    "sort": {"price": "asc"}
}

resp3 = scraper.post(search_url, json=query3, timeout=30)
if resp3.status_code == 200:
    data3 = resp3.json()
    total3 = data3.get('total')
    search_id3 = data3.get('id')
    print(f"   Total with name filter: {total3}")
    print(f"   Search ID: {search_id3}")
    
    # Fetch first 3 results to see what we're getting
    item_ids = data3.get('result', [])[:3]
    if item_ids:
        fetch_url = f"https://www.pathofexile.com/api/trade2/fetch/{','.join(item_ids)}"
        fetch_resp = scraper.get(fetch_url, params={"query": search_id3}, timeout=30)
        
        if fetch_resp.status_code == 200:
            items = fetch_resp.json().get('result', [])
            print(f"\n   First 3 results:")
            for idx, item_result in enumerate(items, 1):
                item = item_result.get('item', {})
                name = item.get('name', '')
                type_line = item.get('typeLine', '')
                frame = item.get('frameType', 0)  # 0=normal, 1=magic, 2=rare, 3=unique
                
                rarity_map = {0: 'Normal', 1: 'Magic', 2: 'Rare', 3: 'Unique'}
                print(f"      {idx}. {name} - {type_line} [{rarity_map.get(frame)}]")

print("\n" + "="*70)
print("DIAGNOSIS")
print("="*70)
print("The 'name' field in PoE2 Trade API might be:")
print("  1. Searching in item descriptions/mods (causing false matches)")
print("  2. Case-sensitive or requires exact match")
print("  3. Working correctly but total count is bugged")
print("\n🔍 Check the 'First 3 results' above:")
print("  - If they're all 'Scold's Bridle' → Total count is wrong but results are OK")
print("  - If they're random items → Name search is broken")
print("="*70)
