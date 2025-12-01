"""
Test different filter formats to find the correct one
Based on PoE1 Trade API and community examples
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
print("TESTING DIFFERENT FILTER FORMATS")
print("="*70)

tests = [
    {
        "name": "1. Current format (nested filters)",
        "query": {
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
    },
    {
        "name": "2. Flat filter structure",
        "query": {
            "query": {
                "name": "Scold's Bridle",
                "stats": [{"type": "and", "filters": []}],
                "filters": {
                    "rarity": {"option": "unique"}
                }
            },
            "sort": {"price": "asc"}
        }
    },
    {
        "name": "3. Type_filters without nested filters",
        "query": {
            "query": {
                "name": "Scold's Bridle",
                "stats": [{"type": "and", "filters": []}],
                "filters": {
                    "type_filters": {
                        "rarity": {"option": "unique"}
                    }
                }
            },
            "sort": {"price": "asc"}
        }
    },
    {
        "name": "4. Without stats array",
        "query": {
            "query": {
                "name": "Scold's Bridle",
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
    }
]

results = []

for test in tests:
    print(f"\n{'='*70}")
    print(test['name'])
    print('-'*70)
    print(json.dumps(test['query'], indent=2))
    
    response = scraper.post(search_url, json=test['query'], timeout=30)
    
    if response.status_code == 200:
        data = response.json()
        total = data.get('total')
        search_id = data.get('id')
        print(f"\n✅ Success!")
        print(f"   Total: {total}")
        print(f"   Search ID: {search_id}")
        results.append((test['name'], total, search_id))
    else:
        print(f"\n❌ Failed: {response.status_code}")
        print(response.text[:200])
        results.append((test['name'], None, None))

print(f"\n{'='*70}")
print("RESULTS SUMMARY")
print('='*70)

for name, total, search_id in results:
    if total is not None:
        print(f"✅ {name:40} Total: {total:6}")
    else:
        print(f"❌ {name:40} FAILED")

print("\n💡 Analysis:")
print("   - All should return ~20-30 for Scold's Bridle (unique item)")
print("   - If returning 8000+, the filter is not working")
print("   - The format with lowest total is likely correct")
print('='*70)
