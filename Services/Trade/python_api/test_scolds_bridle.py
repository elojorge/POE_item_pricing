"""
Test with actual game item: Scold's Bridle
"""

import json
from trade_client import PoE2TradeClient
from models import Item

def test_scolds_bridle():
    """Test with Scold's Bridle unique helmet"""
    
    print("="*70)
    print("TESTING: Scold's Bridle (Unique Helmet)")
    print("="*70)
    
    # Item data from game
    item = Item(
        name="Scold's Bridle",
        base_type="Energy Shield",  # Will test if this works or needs adjustment
        rarity="unique",
        item_level=81,
        quality=20,
        sockets=1,
        corrupted=True
    )
    
    client = PoE2TradeClient()
    
    print("\n1️⃣ Test with exact name")
    print("-"*70)
    result = client.search(item)
    
    if result:
        print(f"✅ Success!")
        print(f"   Search ID: {result.id}")
        print(f"   Total Results: {result.total}")
        print(f"   URL: {result.url}")
        print(f"\n   🌐 Open this URL in browser to verify:")
        print(f"   {result.url}")
        
        if result.total > 0:
            print(f"\n   📊 Found {result.total} listings")
            print(f"   Sample IDs: {result.result[:3]}")
        else:
            print(f"\n   ⚠️ No results found - item may not be listed currently")
    else:
        print(f"❌ Search failed")
    
    print("\n" + "="*70)
    print("TEST COMPLETE")
    print("="*70)
    
    return result

def test_variations():
    """Test different query variations for unique helmets"""
    
    print("\n" + "="*70)
    print("TESTING VARIATIONS")
    print("="*70)
    
    client = PoE2TradeClient()
    
    tests = [
        {
            "desc": "Name only",
            "item": Item(name="Scold's Bridle", rarity="unique")
        },
        {
            "desc": "Name without apostrophe",
            "item": Item(name="Scolds Bridle", rarity="unique")
        },
        {
            "desc": "Generic unique helmet search",
            "item": Item(base_type="Grim Helmet", rarity="unique")  # Valid PoE2 base
        }
    ]
    
    results = []
    
    for i, test in enumerate(tests, 1):
        print(f"\n{i}. {test['desc']}")
        print("-"*70)
        
        result = client.search(test['item'])
        
        if result:
            print(f"✅ {result.total} results - {result.url}")
            results.append((test['desc'], True, result.total, result.url))
        else:
            print(f"❌ Failed")
            results.append((test['desc'], False, 0, None))
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    for desc, success, total, url in results:
        status = "✅" if success else "❌"
        print(f"{status} {desc:35} ({total} results)")
    
    return results

if __name__ == "__main__":
    print("="*70)
    print("REAL GAME ITEM TEST")
    print("Testing with: Scold's Bridle (Unique Helmet from PoE2)")
    print("="*70)
    
    # Main test
    main_result = test_scolds_bridle()
    
    # Variation tests
    variation_results = test_variations()
    
    print("\n" + "="*70)
    print("FINAL SUMMARY")
    print("="*70)
    
    if main_result:
        print("✅ Main test passed")
        print(f"\n📋 Copy this URL to test in browser:")
        print(f"{main_result.url}")
    else:
        print("❌ Main test failed")
    
    success_count = sum(1 for _, success, _, _ in variation_results if success)
    print(f"\nVariation tests: {success_count}/{len(variation_results)} passed")
    
    print("\n💡 Next steps:")
    print("  1. Copy the URL above and paste in browser")
    print("  2. Verify it shows Scold's Bridle listings")
    print("  3. Check if filters (rarity, etc) are applied correctly")
    print("="*70)
