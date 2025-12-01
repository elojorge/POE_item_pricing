"""
Test: Open different URL formats to find which works for PoE2
"""

import webbrowser
import time
from trade_client import PoE2TradeClient
from models import Item

item = Item(name="Scold's Bridle", rarity="unique")
client = PoE2TradeClient()
result = client.search(item)

if result:
    search_id = result.id
    league = "Rise%20of%20the%20Abyssal"
    
    urls = {
        "1. With item IDs (current)": result.url,
        "2. Without item IDs": f"https://www.pathofexile.com/trade2/search/poe2/{league}/{search_id}",
        "3. Alternative path": f"https://www.pathofexile.com/trade/search/poe2/{league}/{search_id}",
    }
    
    print("="*70)
    print("TESTING DIFFERENT URL FORMATS")
    print("="*70)
    
    for name, url in urls.items():
        print(f"\n{name}")
        print(f"URL: {url[:100]}...")
        print("\nOpening in 2 seconds...")
        time.sleep(2)
        webbrowser.open(url)
        
        response = input("Does this URL work? (y/n): ").lower()
        if response == 'y':
            print(f"\n✅ Found working URL format: {name}")
            print(f"   {url}")
            break
        else:
            print("Trying next format...")
            time.sleep(1)
