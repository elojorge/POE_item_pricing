import sys
import json
from trade_client import PoE2TradeClient
from models import Item

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No item data provided"}))
        sys.exit(1)
    
    try:
        item_data = json.loads(sys.argv[1])
        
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
            print(json.dumps(output))
            sys.exit(0)
        else:
            print(json.dumps({"error": "Failed to search trade"}))
            sys.exit(1)
    
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)

if __name__ == "__main__":
    main()
