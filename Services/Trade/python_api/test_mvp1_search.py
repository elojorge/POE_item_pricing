"""
Test MVP1 implementation with real PoE2 items
Tests: Unique, Rare, and Magic items
"""

import sys
import json
from trade_client import PoE2TradeClient
from models import Item

def test_unique_item():
    """Test with a known Unique item"""
    print("\n" + "="*70)
    print("TEST 1: Unique Item - Slitherpinch (Unique Gloves)")
    print("="*70)
    
    item = Item(
        name="Slitherpinch",
        base_type="Strapped Mitts",
        rarity="unique"
    )
    
    client = PoE2TradeClient()
    response = client.search(item)
    
    if response:
        print(f"✅ Success!")
        print(f"Search ID: {response.id}")
        print(f"Total Results: {response.total}")
        print(f"URL: {response.url}")
        print(f"First 5 Item IDs: {response.result[:5]}")
    else:
        print(f"❌ Failed to search")
    
    return response

def test_rare_item():
    """Test with a Rare item (base type search)"""
    print("\n" + "="*70)
    print("TEST 2: Rare Item - Generic Rare Staff")
    print("="*70)
    
    item = Item(
        name=None,
        base_type="Gnarled Staff",
        rarity="rare"
    )
    
    client = PoE2TradeClient()
    response = client.search(item)
    
    if response:
        print(f"✅ Success!")
        print(f"Search ID: {response.id}")
        print(f"Total Results: {response.total}")
        print(f"URL: {response.url}")
        print(f"First 5 Item IDs: {response.result[:5]}")
    else:
        print(f"❌ Failed to search")
    
    return response

def test_magic_item():
    """Test with a Magic item"""
    print("\n" + "="*70)
    print("TEST 3: Magic Item - Magic Amulet")
    print("="*70)
    
    item = Item(
        name=None,
        base_type="Jade Amulet",
        rarity="magic"
    )
    
    client = PoE2TradeClient()
    response = client.search(item)
    
    if response:
        print(f"✅ Success!")
        print(f"Search ID: {response.id}")
        print(f"Total Results: {response.total}")
        print(f"URL: {response.url}")
        print(f"First 5 Item IDs: {response.result[:5]}")
    else:
        print(f"❌ Failed to search")
    
    return response

def test_query_structure():
    """Debug: Print the actual query being sent"""
    print("\n" + "="*70)
    print("DEBUG: Query Structure for Unique Item")
    print("="*70)
    
    item = Item(
        name="Slitherpinch",
        base_type="Strapped Mitts",
        rarity="unique"
    )
    
    client = PoE2TradeClient()
    query = client.build_search_query(item)
    
    full_request = {
        "query": query,
        "sort": {"price": "asc"}
    }
    
    print(json.dumps(full_request, indent=2))

if __name__ == "__main__":
    print("="*70)
    print("MVP1 TRADE CLIENT TEST")
    print("Testing search functionality with PoE2 Trade API")
    print("="*70)
    
    # First, debug the query structure
    test_query_structure()
    
    # Test 1: Unique item (should have exact name match)
    result1 = test_unique_item()
    
    # Test 2: Rare item (base type search)
    result2 = test_rare_item()
    
    # Test 3: Magic item
    result3 = test_magic_item()
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Unique Item Test: {'✅ PASSED' if result1 else '❌ FAILED'}")
    print(f"Rare Item Test:   {'✅ PASSED' if result2 else '❌ FAILED'}")
    print(f"Magic Item Test:  {'✅ PASSED' if result3 else '❌ FAILED'}")
    print("="*70)
    
    if result1 or result2 or result3:
        print("\n📋 Next Steps:")
        print("1. Open the URLs in browser to verify filters are applied")
        print("2. Check if results match expected items")
        print("3. Validate search quality")
    else:
        print("\n⚠️ All tests failed - check API endpoint and query structure")
