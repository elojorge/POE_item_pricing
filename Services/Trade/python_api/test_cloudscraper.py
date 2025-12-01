import cloudscraper
import json

print("Testing cloudscraper with PoE Trade API...")
print()

scraper = cloudscraper.create_scraper(
    browser={
        'browser': 'chrome',
        'platform': 'windows',
        'mobile': False
    }
)

url = "https://www.pathofexile.com/api/trade/search/poe2/Rise%20of%20the%20Abyssal"

headers = {
    "User-Agent": "PoE2TradeAPI/1.0.0",
    "Content-Type": "application/json"
}

scraper.headers.update(headers)

test_body = {
    "query": {
        "status": {"option": "online"},
        "stats": [{"type": "and", "filters": []}]
    },
    "sort": {"price": "asc"}
}

print(f"URL: {url}")
print(f"Request body: {json.dumps(test_body, indent=2)}")
print()

try:
    print("Sending request...")
    response = scraper.post(url, json=test_body, timeout=30)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print()
    
    if response.status_code == 200:
        data = response.json()
        print("✅ SUCCESS!")
        print(f"Search ID: {data.get('id')}")
        print(f"Total Results: {data.get('total')}")
        print(f"Result IDs: {data.get('result', [])[:5]}")
    else:
        print(f"❌ Failed: {response.text[:500]}")
        
except Exception as e:
    print(f"❌ Error: {e}")
