import requests
import json

url = "https://www.pathofexile.com/api/trade/search/poe2/Rise%20of%20the%20Abyssal"

headers = {
    "User-Agent": "PoE2TradeAPI/1.0.0",
    "Content-Type": "application/json"
}

tests = [
    {
        "name": "Empty query",
        "body": {
            "query": {
                "status": {"option": "online"}
            },
            "sort": {"price": "asc"}
        }
    },
    {
        "name": "Just stats",
        "body": {
            "query": {
                "status": {"option": "online"},
                "stats": [{"type": "and", "filters": []}]
            },
            "sort": {"price": "asc"}
        }
    },
    {
        "name": "With term search",
        "body": {
            "query": {
                "status": {"option": "online"},
                "term": "helmet"
            },
            "sort": {"price": "asc"}
        }
    }
]

for test in tests:
    print(f"\n{'='*60}")
    print(f"Test: {test['name']}")
    print(f"Body: {json.dumps(test['body'], indent=2)}")
    print(f"{'='*60}")
    
    try:
        response = requests.post(url, json=test['body'], headers=headers)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n✅ SUCCESS! Search ID: {data.get('id')}, Total: {data.get('total')}")
            break
    except Exception as e:
        print(f"Error: {e}")
