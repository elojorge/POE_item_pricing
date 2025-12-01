"""
Search for exact base type names in /api/trade2/data/items
to find correct spelling for queries
"""

import cloudscraper
import json

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

print("="*70)
print("SEARCHING FOR BASE TYPES IN POE2 ITEMS DATA")
print("="*70)

# Fetch items data
url = "https://www.pathofexile.com/api/trade2/data/items"
response = scraper.get(url, timeout=10)

if response.status_code != 200:
    print(f"❌ Failed to fetch items: {response.status_code}")
    exit(1)

data = response.json()
print(f"✅ Loaded {len(data.get('result', []))} item categories\n")

# Search terms we're interested in
search_terms = [
    "Strapped Mitts",
    "Gnarled Staff",
    "Jade Amulet",
    "staff",
    "mitts",
    "glove"
]

print("="*70)
print("SEARCH RESULTS")
print("="*70)

for term in search_terms:
    print(f"\n🔍 Searching for: '{term}'")
    print("-" * 70)
    
    matches = []
    term_lower = term.lower()
    
    for category in data.get('result', []):
        for entry in category.get('entries', []):
            item_type = entry.get('type', '')
            if term_lower in item_type.lower():
                matches.append({
                    'category': category.get('label', 'Unknown'),
                    'type': item_type,
                    'disc': entry.get('disc', '')
                })
    
    if matches:
        print(f"Found {len(matches)} matches:")
        for i, match in enumerate(matches[:10], 1):  # Show max 10
            disc = f" ({match['disc']})" if match['disc'] else ""
            print(f"  {i}. [{match['category']}] {match['type']}{disc}")
        if len(matches) > 10:
            print(f"  ... and {len(matches) - 10} more")
    else:
        print("  ❌ No matches found")

print("\n" + "="*70)
print("EXACT BASE TYPE LOOKUP")
print("="*70)

# Look for exact glove types
print("\n🔍 All Glove types:")
print("-" * 70)
for category in data.get('result', []):
    if 'glove' in category.get('label', '').lower() or 'armour' in category.get('label', '').lower():
        for entry in category.get('entries', []):
            item_type = entry.get('type', '')
            if 'mitt' in item_type.lower() or 'glove' in item_type.lower() or 'gauntlet' in item_type.lower():
                print(f"  • {item_type}")

print("\n🔍 All Staff types:")
print("-" * 70)
for category in data.get('result', []):
    for entry in category.get('entries', []):
        item_type = entry.get('type', '')
        if 'staff' in item_type.lower() and 'quarter' not in item_type.lower():
            print(f"  • {item_type}")
