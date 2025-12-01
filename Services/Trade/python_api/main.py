from trade_client import PoE2TradeClient
from models import Item
import webbrowser


def main():
    client = PoE2TradeClient()
    
    item = Item(
        base_type="Helmet"
    )
    
    print(f"Searching for: {item.base_type}")
    print()
    
    result = client.search(item)
    
    if result:
        print(f"Search ID: {result.id}")
        print(f"Total Results: {result.total}")
        print(f"Trade URL: {result.url}")
        print()
        
        open_browser = input("Open in browser? (y/n): ").lower()
        if open_browser == 'y':
            webbrowser.open(result.url)
            print("Opened in browser!")
    else:
        print("Failed to search trade.")


if __name__ == "__main__":
    main()
