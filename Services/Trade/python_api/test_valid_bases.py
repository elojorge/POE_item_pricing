"""
Test with CORRECT base type names found in /api/trade2/data/items
"""

import cloudscraper
import json
from urllib.parse import quote

def test_valid_base_types():
    """Test with actual PoE2 base types"""
    
    scraper = cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    )
    
    league = "Rise of the Abyssal"
    base_url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"
    
    tests = [
        {
            "name": "Jade Amulet (Magic)",
            "query": {
                "query": {
                    "type": "Jade Amulet",
                    "stats": [{"type": "and", "filters": []}],
                    "filters": {
                        "type_filters": {
                            "filters": {
                                "rarity": {"option": "magic"}
                            }
                        }
                    }
                },
                "sort": {"price": "asc"}
            }
        },
        {
            "name": "Ashen Staff (Rare)",
            "query": {
                "query": {
                    "type": "Ashen Staff",
                    "stats": [{"type": "and", "filters": []}],
                    "filters": {
                        "type_filters": {
                            "filters": {
                                "rarity": {"option": "rare"}
                            }
                        }
                    }
                },
                "sort": {"price": "asc"}
            }
        },
        {
            "name": "Plated Mitts (Any)",
            "query": {
                "query": {
                    "type": "Plated Mitts",
                    "stats": [{"type": "and", "filters": []}]
                },
                "sort": {"price": "asc"}
            }
        }
    ]
    
    results = []
    
    for test in tests:
        print("\n" + "="*70)
        print(f"TEST: {test['name']}")
        print("="*70)
        print("Query:")
        print(json.dumps(test['query'], indent=2))
        
        try:
            response = scraper.post(base_url, json=test['query'], timeout=30)
            print(f"\nStatus: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                search_id = data.get('id')
                total = data.get('total', 0)
                result_ids = data.get('result', [])
                
                url = f"https://www.pathofexile.com/trade2/search/poe2/{quote(league)}/{search_id}"
                
                print(f"✅ Success!")
                print(f"Search ID: {search_id}")
                print(f"Total Results: {total}")
                print(f"URL: {url}")
                print(f"First 3 Item IDs: {result_ids[:3]}")
                
                results.append((test['name'], True, url))
            else:
                print(f"❌ Failed: {response.text}")
                results.append((test['name'], False, None))
                
        except Exception as e:
            print(f"❌ Exception: {e}")
            results.append((test['name'], False, None))
    
    return results

if __name__ == "__main__":
    print("="*70)
    print("TESTING WITH VALID POE2 BASE TYPES")
    print("="*70)
    
    results = test_valid_base_types()
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    
    for name, success, url in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{name:30} {status}")
        if url:
            print(f"  → {url}")
    
    print("="*70)
