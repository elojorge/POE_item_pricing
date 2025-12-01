"""
Test different query structures to debug 400 errors
Based on Phase 1 endpoint data and community examples
"""

import cloudscraper
import json
from urllib.parse import quote

def test_minimal_query():
    """Test 1: Absolute minimal query"""
    print("\n" + "="*70)
    print("TEST 1: Minimal Query (type only)")
    print("="*70)
    
    scraper = cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    )
    
    query = {
        "query": {
            "type": "Jade Amulet",
            "stats": [{"type": "and", "filters": []}]
        },
        "sort": {"price": "asc"}
    }
    
    print("Query:")
    print(json.dumps(query, indent=2))
    
    league = "Rise of the Abyssal"
    url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"
    
    try:
        response = scraper.post(url, json=query, timeout=30)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Search ID: {data.get('id')}, Total: {data.get('total')}")
            return data.get('id')
        else:
            print(f"❌ Failed: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Exception: {e}")
        return None

def test_name_only_query():
    """Test 2: Name only query (for Uniques)"""
    print("\n" + "="*70)
    print("TEST 2: Name Only Query (Unique)")
    print("="*70)
    
    scraper = cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    )
    
    query = {
        "query": {
            "name": "Slitherpinch",
            "stats": [{"type": "and", "filters": []}]
        },
        "sort": {"price": "asc"}
    }
    
    print("Query:")
    print(json.dumps(query, indent=2))
    
    league = "Rise of the Abyssal"
    url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"
    
    try:
        response = scraper.post(url, json=query, timeout=30)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Search ID: {data.get('id')}, Total: {data.get('total')}")
            return data.get('id')
        else:
            print(f"❌ Failed: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Exception: {e}")
        return None

def test_name_and_type_query():
    """Test 3: Name + Type (full Unique query)"""
    print("\n" + "="*70)
    print("TEST 3: Name + Type Query (Unique)")
    print("="*70)
    
    scraper = cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    )
    
    query = {
        "query": {
            "name": "Slitherpinch",
            "type": "Strapped Mitts",
            "stats": [{"type": "and", "filters": []}]
        },
        "sort": {"price": "asc"}
    }
    
    print("Query:")
    print(json.dumps(query, indent=2))
    
    league = "Rise of the Abyssal"
    url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"
    
    try:
        response = scraper.post(url, json=query, timeout=30)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Search ID: {data.get('id')}, Total: {data.get('total')}")
            return data.get('id')
        else:
            print(f"❌ Failed: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Exception: {e}")
        return None

def test_with_filters_query():
    """Test 4: Type + Rarity filter"""
    print("\n" + "="*70)
    print("TEST 4: Type + Rarity Filter")
    print("="*70)
    
    scraper = cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    )
    
    query = {
        "query": {
            "type": "Gnarled Staff",
            "stats": [{"type": "and", "filters": []}],
            "filters": {
                "type_filters": {
                    "filters": {
                        "rarity": {"option": "rare"}
                    }
                }
            }
        },
        "sort": {"price": "asc"}
    }
    
    print("Query:")
    print(json.dumps(query, indent=2))
    
    league = "Rise of the Abyssal"
    url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"
    
    try:
        response = scraper.post(url, json=query, timeout=30)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Search ID: {data.get('id')}, Total: {data.get('total')}")
            return data.get('id')
        else:
            print(f"❌ Failed: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Exception: {e}")
        return None

def test_without_stats_array():
    """Test 5: Without stats array (minimal)"""
    print("\n" + "="*70)
    print("TEST 5: Without Stats Array")
    print("="*70)
    
    scraper = cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    )
    
    query = {
        "query": {
            "type": "Jade Amulet"
        },
        "sort": {"price": "asc"}
    }
    
    print("Query:")
    print(json.dumps(query, indent=2))
    
    league = "Rise of the Abyssal"
    url = f"https://www.pathofexile.com/api/trade2/search/poe2/{quote(league)}"
    
    try:
        response = scraper.post(url, json=query, timeout=30)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Search ID: {data.get('id')}, Total: {data.get('total')}")
            return data.get('id')
        else:
            print(f"❌ Failed: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Exception: {e}")
        return None

if __name__ == "__main__":
    print("="*70)
    print("QUERY STRUCTURE DEBUG TEST")
    print("Testing different query variations")
    print("="*70)
    
    results = []
    
    results.append(("Minimal (type only)", test_minimal_query()))
    results.append(("Name only (Unique)", test_name_only_query()))
    results.append(("Name + Type", test_name_and_type_query()))
    results.append(("Type + Rarity", test_with_filters_query()))
    results.append(("Without stats[]", test_without_stats_array()))
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    for name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{name:25} {status}")
    print("="*70)
