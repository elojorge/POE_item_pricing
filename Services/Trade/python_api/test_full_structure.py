import cloudscraper
import json

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

url = "https://www.pathofexile.com/api/trade/search/poe2/Rise%20of%20the%20Abyssal"

body = {
    "query": {
        "status": {
            "option": "any"
        },
        "term": ""
    },
    "sort": {
        "price": "asc"
    }
}

print("Testing with full structure from PoE Overlay pattern...")
print(json.dumps(body, indent=2))
print()

try:
    response = scraper.post(url, json=body, timeout=30)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ SUCCESS!")
        print(f"Search ID: {data.get('id')}")
        print(f"Total: {data.get('total')}")
        print(f"URL: https://www.pathofexile.com/trade/search/poe2/Rise%20of%20the%20Abyssal/{data.get('id')}")
    else:
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"Error: {e}")
