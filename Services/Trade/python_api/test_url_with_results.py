"""
Test: URL format with item IDs to show results immediately
"""

import webbrowser
import time
from trade_client import PoE2TradeClient
from models import Item

def test_url_with_results():
    print("="*70)
    print("TESTING: URL with Item IDs (shows results immediately)")
    print("="*70)
    
    item = Item(
        name="Scold's Bridle",
        rarity="unique"
    )
    
    client = PoE2TradeClient()
    result = client.search(item)
    
    if result and result.id != "fallback":
        print(f"\n✅ Search successful!")
        print(f"   Search ID: {result.id}")
        print(f"   Total results: {result.total}")
        print(f"   Result IDs count: {len(result.result)}")
        
        print(f"\n🔗 Generated URL:")
        print(f"   {result.url}")
        
        # Check URL format
        if ',' in result.url:
            print(f"\n✅ URL includes item IDs - will show results immediately!")
            item_count = result.url.split('/')[-1].count(',') + 1
            print(f"   Including {item_count} items in URL")
        else:
            print(f"\n⚠️ URL doesn't include item IDs - may show empty search")
        
        print(f"\n🌐 Opening browser in 3 seconds...")
        print("   The page should now show:")
        print("   1. List of Scold's Bridle items on the left")
        print("   2. First item details on the right")
        print("   3. All filters applied (even if not visible in UI)")
        
        time.sleep(3)
        webbrowser.open(result.url)
        
        print(f"\n✅ Browser opened with results!")
        
        return True
    else:
        print(f"\n❌ Search failed or used fallback")
        return False

if __name__ == "__main__":
    success = test_url_with_results()
    
    if success:
        input("\n\n📋 Verify in browser:\n"
              "   - Do you see a list of Scold's Bridle items?\n"
              "   - Is the first item detail shown on the right?\n"
              "\nPress Enter when verified...")
        print("\n✅ Test complete!")
    else:
        print("\n❌ Test failed")
