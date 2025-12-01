"""
Test: Open browser with the generated URL to verify filters
"""

import webbrowser
import time
from trade_client import PoE2TradeClient
from models import Item

def test_browser_open():
    print("="*70)
    print("BROWSER TEST: Scold's Bridle")
    print("="*70)
    
    item = Item(
        name="Scold's Bridle",
        base_type=None,
        rarity="unique",
        item_level=81
    )
    
    client = PoE2TradeClient()
    result = client.search(item)
    
    if result:
        print(f"\n✅ Search successful!")
        print(f"   Total results: {result.total}")
        print(f"   URL: {result.url}")
        
        print(f"\n🌐 Opening browser in 3 seconds...")
        print("   Check if the page shows:")
        print("   1. Item Name filter: Scold's Bridle")
        print("   2. Item Rarity filter: Unique")
        print("   3. Results showing only Scold's Bridle helmets")
        
        time.sleep(3)
        webbrowser.open(result.url)
        
        print("\n✅ Browser opened!")
        print("\n📋 Manual verification steps:")
        print("   1. Wait for page to load")
        print("   2. Check if 'Scold's Bridle' appears in search")
        print("   3. Verify rarity is set to 'Unique'")
        print("   4. Check if results match the item")
        print("\n   If filters are NOT visible but results are correct:")
        print("   → The API is working, it's just a UI display issue")
        
        return True
    else:
        print("\n❌ Search failed!")
        return False

if __name__ == "__main__":
    test_browser_open()
    
    input("\n\nPress Enter when you've verified the page...")
    print("\n✅ Test complete!")
