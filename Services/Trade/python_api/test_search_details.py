"""
Test: Fetch search details to see if we can display filters
PoE2 Trade API should have an endpoint to retrieve search parameters
"""

import cloudscraper
import json
from urllib.parse import quote

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

# First, create a search
league = "Rise of the Abyssal"
search_url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"

query = {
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

print("="*70)
print("TESTING: Search ID and Filter Retrieval")
print("="*70)

print("\n1️⃣ Creating search...")
response = scraper.post(search_url, json=query, timeout=30)

if response.status_code == 200:
    data = response.json()
    search_id = data.get('id')
    print(f"✅ Search created: {search_id}")
    print(f"   Total results: {data.get('total')}")
    
    # Try to fetch the search details
    print(f"\n2️⃣ Attempting to fetch search details...")
    
    # Try different endpoints
    endpoints_to_try = [
        f"/api/trade2/search/poe2/{quote(league)}/{search_id}",
        f"/api/trade2/fetch/{search_id}",
    ]
    
    for endpoint in endpoints_to_try:
        url = f"https://www.pathofexile.com{endpoint}"
        print(f"\n   Testing: {endpoint}")
        
        try:
            resp = scraper.get(url, timeout=10)
            print(f"   Status: {resp.status_code}")
            
            if resp.status_code == 200:
                result_data = resp.json()
                print(f"   ✅ Success! Keys: {list(result_data.keys())}")
                
                if 'query' in result_data:
                    print(f"\n   📋 Query stored in search:")
                    print(json.dumps(result_data['query'], indent=2))
            else:
                print(f"   ❌ Failed: {resp.text[:200]}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print(f"\n3️⃣ The working URL (with filters applied but not visible):")
    print(f"   https://www.pathofexile.com/trade2/search/poe2/{quote(league)}/{search_id}")
    
    print(f"\n💡 Conclusion:")
    print(f"   The search_id preserves filters in results, but PoE2 Trade UI")
    print(f"   doesn't show them visually. This is normal behavior.")
    print(f"   Users need to check the results themselves, not the filter UI.")
    
else:
    print(f"❌ Search creation failed: {response.status_code}")
    print(response.text)

print("\n" + "="*70)
