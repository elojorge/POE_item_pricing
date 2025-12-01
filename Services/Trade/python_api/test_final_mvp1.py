"""
Final MVP1 validation with real-world test cases
Tests actual item searches that users would perform
"""

import sys
from trade_client import PoE2TradeClient
from models import Item

def print_separator():
    print("\n" + "="*70)

def test_real_world_searches():
    """Test searches that real users would perform"""
    
    client = PoE2TradeClient()
    
    test_cases = [
        {
            "desc": "Unique Amulet - Astramentis",
            "item": Item(name="Astramentis", rarity="unique"),
            "expected": "Should find the unique amulet if listed"
        },
        {
            "desc": "Rare Staff - Any Ashen Staff with good mods",
            "item": Item(base_type="Ashen Staff", rarity="rare"),
            "expected": "Should show all rare Ashen Staffs"
        },
        {
            "desc": "Magic Ring - Any Jade Ring",
            "item": Item(base_type="Jade Ring", rarity="magic"),
            "expected": "Should show magic Jade Rings"
        },
        {
            "desc": "Rare Body Armour - Adorned Chainmail",
            "item": Item(base_type="Adorned Chainmail", rarity="rare"),
            "expected": "Should show rare Adorned Chainmail"
        },
        {
            "desc": "Any Jade Amulet (no rarity filter)",
            "item": Item(base_type="Jade Amulet"),
            "expected": "Should show all Jade Amulets"
        }
    ]
    
    results = []
    
    for i, test_case in enumerate(test_cases, 1):
        print_separator()
        print(f"TEST {i}: {test_case['desc']}")
        print("-" * 70)
        print(f"Expected: {test_case['expected']}")
        print()
        
        result = client.search(test_case['item'])
        
        if result:
            print(f"✅ Query succeeded")
            print(f"   Search ID: {result.id}")
            print(f"   Results: {result.total} items found")
            print(f"   URL: {result.url}")
            
            if result.total > 0:
                print(f"   Sample IDs: {result.result[:2]}")
            
            results.append({
                'name': test_case['desc'],
                'success': True,
                'total': result.total,
                'url': result.url
            })
        else:
            print(f"❌ Query failed")
            results.append({
                'name': test_case['desc'],
                'success': False,
                'total': 0,
                'url': None
            })
    
    return results

def main():
    print("="*70)
    print("MVP1 FINAL VALIDATION TEST")
    print("Real-world PoE2 Trade searches")
    print("="*70)
    
    results = test_real_world_searches()
    
    print_separator()
    print("SUMMARY")
    print("="*70)
    
    success_count = sum(1 for r in results if r['success'])
    
    for result in results:
        status = "✅" if result['success'] else "❌"
        total = f"({result['total']} results)" if result['success'] else ""
        print(f"{status} {result['name']:45} {total}")
    
    print("-" * 70)
    print(f"Success Rate: {success_count}/{len(results)}")
    
    if success_count == len(results):
        print("\n🎉 All tests passed! MVP1 is ready for integration.")
        print("\n📋 Next Steps:")
        print("  1. Test URLs in browser to verify results")
        print("  2. Update C# PythonTradeClient if needed")
        print("  3. Test with real game items via overlay")
        print("  4. Add rate limiting and retry logic")
    else:
        print("\n⚠️ Some tests failed. Review errors above.")
    
    print("="*70)

if __name__ == "__main__":
    main()
