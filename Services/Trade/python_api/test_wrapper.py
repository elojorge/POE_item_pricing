"""
Test the wrapper that C# calls to ensure it works correctly
"""

import sys
import json

# Simulate C# calling the wrapper
test_items = [
    {
        "name": "Astramentis",
        "base_type": None,
        "rarity": "unique",
        "item_level": None,
        "quality": None,
        "sockets": None,
        "corrupted": False
    },
    {
        "name": None,
        "base_type": "Ashen Staff",
        "rarity": "rare",
        "item_level": 65,
        "quality": 15,
        "sockets": 3,
        "corrupted": False
    },
    {
        "name": None,
        "base_type": "Jade Amulet",
        "rarity": "magic",
        "item_level": None,
        "quality": None,
        "sockets": None,
        "corrupted": False
    }
]

print("="*70)
print("TESTING C# WRAPPER INTEGRATION")
print("="*70)

for i, item_data in enumerate(test_items, 1):
    print(f"\nTest {i}: {item_data.get('name') or item_data.get('base_type')} ({item_data['rarity']})")
    print("-"*70)
    
    # Simulate sys.argv[1]
    item_json = json.dumps(item_data)
    print(f"Input JSON: {item_json}")
    
    # Import and run the wrapper logic
    from trade_client import PoE2TradeClient
    from models import Item
    
    item = Item(
        name=item_data.get("name"),
        base_type=item_data.get("base_type"),
        rarity=item_data.get("rarity"),
        item_level=item_data.get("item_level"),
        quality=item_data.get("quality"),
        sockets=item_data.get("sockets"),
        corrupted=item_data.get("corrupted", False)
    )
    
    client = PoE2TradeClient()
    result = client.search(item)
    
    if result:
        output = {
            "url": result.url,
            "total": result.total,
            "search_id": result.id
        }
        print(f"✅ Output JSON: {json.dumps(output, indent=2)}")
    else:
        print("❌ No result returned")

print("\n" + "="*70)
print("All wrapper tests completed")
print("="*70)
