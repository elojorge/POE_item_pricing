import sys
import os

# Add the python_api directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Services', 'Trade', 'python_api'))

from trade_client import PoE2TradeClient
from models import Item

# Create client
client = PoE2TradeClient()

# Test item - Scold's Bridle
item = Item(
    name="Scold's Bridle",
    base_type="Jade Tiara",
    rarity="Unique",
    item_level=82
)

print("Testing direct C# simulation...")
print(f"Item: {item.name}")

try:
    result = client.search(item)
    print(f"\n✅ SUCCESS!")
    print(f"   URL: {result.url}")
    print(f"   Total: {result.total}")
    print(f"   Results: {len(result.result)}")
    
    # Open browser
    import webbrowser
    webbrowser.open(result.url)
    print("\n✅ Browser opened with URL!")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
