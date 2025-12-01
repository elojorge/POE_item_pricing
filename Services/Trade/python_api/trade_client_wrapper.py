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
        
        # Debug: log item recebido
        sys.stderr.write(f"DEBUG: Item recebido do C#:\n")
        sys.stderr.write(f"  Name: {item_data.get('name')}\n")
        sys.stderr.write(f"  Base: {item_data.get('base_type')}\n")
        sys.stderr.write(f"  Rarity: {item_data.get('rarity')}\n")
        sys.stderr.write(f"  Explicit Mods: {item_data.get('explicit_mods', [])}\n")
        sys.stderr.write(f"  Implicit Mods: {item_data.get('implicit_mods', [])}\n")
        
        item = Item(
            name=item_data.get("name"),
            base_type=item_data.get("base_type"),
            rarity=item_data.get("rarity"),
            item_level=item_data.get("item_level"),
            quality=item_data.get("quality"),
            sockets=item_data.get("sockets"),
            corrupted=item_data.get("corrupted", False),
            explicit_mods=item_data.get("explicit_mods", []),
            implicit_mods=item_data.get("implicit_mods", [])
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
