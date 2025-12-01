import requests

leagues_url = "https://www.pathofexile.com/api/trade/data/leagues"

print("Testing leagues endpoint...")
response = requests.get(leagues_url)
print(f"Status: {response.status_code}")
print(f"Response: {response.text[:1000]}")
