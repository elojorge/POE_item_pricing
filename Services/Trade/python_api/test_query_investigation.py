"""
Deep investigation: Why is the search returning wrong results?
Let's verify the query is being sent correctly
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
print("INVESTIGATION: Query Application")
print("="*70)

# Test 1: Name only (should work)
print("\n📝 Test 1: Name only")
print("-"*70)
query1 = {
    "query": {
        "name": "Scold's Bridle",
        "stats": [{"type": "and", "filters": []}]
    },
    "sort": {"price": "asc"}
}

print("Query:")
print(json.dumps(query1, indent=2))

response1 = scraper.post(search_url, json=query1, timeout=30)
if response1.status_code == 200:
    data1 = response1.json()
    print(f"✅ Status: 200")
    print(f"   Search ID: {data1.get('id')}")
    print(f"   Total: {data1.get('total')}")
    print(f"   URL: https://www.pathofexile.com/trade2/search/poe2/{quote(league)}/{data1.get('id')}")
else:
    print(f"❌ Failed: {response1.status_code}")

# Test 2: Name + Rarity (our current implementation)
print("\n📝 Test 2: Name + Rarity filter")
print("-"*70)
query2 = {
    "query": {
        "name": "Scold's Bridle",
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

print("Query:")
print(json.dumps(query2, indent=2))

response2 = scraper.post(search_url, json=query2, timeout=30)
if response2.status_code == 200:
    data2 = response2.json()
    print(f"✅ Status: 200")
    print(f"   Search ID: {data2.get('id')}")
    print(f"   Total: {data2.get('total')}")
    print(f"   URL: https://www.pathofexile.com/trade2/search/poe2/{quote(league)}/{data2.get('id')}")
else:
    print(f"❌ Failed: {response2.status_code}")

# Test 3: Let's fetch some actual results
print("\n📝 Test 3: Fetching actual item data")
print("-"*70)

if response2.status_code == 200:
    search_id = data2.get('id')
    item_ids = data2.get('result', [])[:5]  # First 5 items
    
    if item_ids:
        fetch_url = f"https://www.pathofexile.com/api/trade2/fetch/{','.join(item_ids)}"
        print(f"Fetching: {fetch_url[:100]}...")
        
        fetch_response = scraper.get(fetch_url, params={"query": search_id}, timeout=30)
        if fetch_response.status_code == 200:
            items_data = fetch_response.json()
            print(f"✅ Got {len(items_data.get('result', []))} items")
            
            for idx, item_result in enumerate(items_data.get('result', [])[:3], 1):
                item_info = item_result.get('item', {})
                print(f"\n   Item {idx}:")
                print(f"      Name: {item_info.get('name')}")
                print(f"      Type: {item_info.get('typeLine')}")
                print(f"      Rarity: {item_info.get('frameType')}")  # 0=normal, 1=magic, 2=rare, 3=unique
        else:
            print(f"❌ Fetch failed: {fetch_response.status_code}")

print("\n" + "="*70)
print("ANALYSIS")
print("="*70)
print("Compare the 'Total' results from Test 1 vs Test 2:")
print("- If they're the same → Rarity filter is being ignored")
print("- If Test 2 has fewer results → Filter is working!")
print("="*70)
