"""
Debug test: Check what JSON is being passed from C# to Python
This simulates the exact flow when clicking the Trade button
"""

import sys
import json
from trade_client import PoE2TradeClient
from models import Item

# Simulate the exact data that C# would send for Scold's Bridle
test_data = {
    "name": "Scold's Bridle",
    "base_type": "Grim Helmet",  # Actual base type in PoE2
    "rarity": "unique",
    "item_level": 81,
    "quality": None,
    "sockets": None,
    "corrupted": False
}

print("="*70)
print("DEBUG: C# TO PYTHON DATA FLOW")
print("="*70)

print("\n📦 Input from C# (simulated):")
print(json.dumps(test_data, indent=2))

print("\n🔧 Creating Item object...")
item = Item(
    name=test_data.get("name"),
    base_type=test_data.get("base_type"),
    rarity=test_data.get("rarity"),
    item_level=test_data.get("item_level"),
    quality=test_data.get("quality"),
    sockets=test_data.get("sockets"),
    corrupted=test_data.get("corrupted", False)
)

print(f"   Name: {item.name}")
print(f"   BaseType: {item.base_type}")
print(f"   Rarity: {item.rarity}")
print(f"   ItemLevel: {item.item_level}")

print("\n🔍 Building search query...")
client = PoE2TradeClient()
query = client.build_search_query(item)

print("\n📝 Query structure:")
print(json.dumps({"query": query, "sort": {"price": "asc"}}, indent=2))

print("\n🚀 Executing search...")
result = client.search(item)

if result:
    print("\n✅ SUCCESS!")
    print(f"   Search ID: {result.id}")
    print(f"   Total: {result.total}")
    print(f"   URL: {result.url}")
    
    output = {
        "url": result.url,
        "total": result.total,
        "search_id": result.id
    }
    
    print("\n📤 Output to C# (JSON):")
    print(json.dumps(output, indent=2))
    
    print("\n🌐 Test this URL in browser:")
    print(result.url)
else:
    print("\n❌ FAILED!")
    print("No result returned from search")

print("\n" + "="*70)
