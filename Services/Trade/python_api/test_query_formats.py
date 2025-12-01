import cloudscraper
import json

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

url = "https://www.pathofexile.com/api/trade/search/poe2/Rise%20of%20the%20Abyssal"

tests = [
    {
        "name": "Minimal query",
        "body": {"query": {"status": {"option": "online"}}}
    },
    {
        "name": "With filters empty",
        "body": {"query": {"status": {"option": "online"}, "filters": {}}}
    },
    {
        "name": "With type helmet",
        "body": {
            "query": {
                "status": {"option": "online"},
                "filters": {
                    "type_filters": {
                        "filters": {
                            "category": {"option": "helmet"}
                        }
                    }
                }
            }
        }
    }
]

for test in tests:
    print(f"\n{'='*60}")
    print(f"Test: {test['name']}")
    print(f"{'='*60}")
    
    try:
        response = scraper.post(url, json=test['body'], timeout=30)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ SUCCESS! Search ID: {data.get('id')}, Total: {data.get('total')}")
            print(f"URL: https://www.pathofexile.com/trade/search/poe2/Rise%20of%20the%20Abyssal/{data.get('id')}")
            break
        else:
            print(f"Response: {response.text[:200]}")
    except Exception as e:
        print(f"Error: {e}")
