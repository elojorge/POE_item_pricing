import cloudscraper
import requests
import time
from typing import Optional, Dict, Any
from urllib.parse import quote
from models import Item, TradeSearchRequest, TradeSearchResponse
from config import API_BASE_URL, LEAGUE, HEADERS


class PoE2TradeClient:
    def __init__(self):
        self.session = cloudscraper.create_scraper(
            browser={
                'browser': 'chrome',
                'platform': 'windows',
                'mobile': False
            }
        )
        self.session.headers.update(HEADERS)
        self.last_request_time = 0
        self.min_request_interval = 1.5
    
    def _rate_limit(self):
        elapsed = time.time() - self.last_request_time
        if elapsed < self.min_request_interval:
            time.sleep(self.min_request_interval - elapsed)
        self.last_request_time = time.time()
    
    def build_search_query(self, item: Item) -> Dict[str, Any]:
        """
        Build MVP1 query: name OR type, rarity, stats array
        
        IMPORTANT NOTES:
        - Using name AND type together causes 400 "Unknown item base type" error
        - For Uniques: use name only (e.g., "name": "Slitherpinch")
        - For Rares/Magic: use type only (e.g., "type": "Ashen Staff")
        - Base type names must match exactly from /api/trade2/data/items
        - stats array with empty filters is required for compatibility
        """
        query = {
            "status": {"option": "online"}
        }
        
        # CRITICAL: Use name OR type, NEVER both
        # Prefer name for Uniques, type for everything else
        if item.rarity and item.rarity.lower() == "unique" and item.name:
            # Unique items: search by name only
            query["name"] = item.name
        elif item.base_type:
            # Rare/Magic/Normal: search by base type
            query["type"] = item.base_type
        elif item.name:
            # Fallback: if only name is provided
            query["name"] = item.name
        
        # Add stats array (required, even if empty)
        query["stats"] = [{"type": "and", "filters": []}]
        
        # Initialize filters
        filters = {}
        
        # Add rarity filter (recommended for better results)
        if item.rarity:
            rarity_map = {
                "normal": "normal",
                "magic": "magic", 
                "rare": "rare",
                "unique": "unique"
            }
            rarity_value = rarity_map.get(item.rarity.lower())
            if rarity_value:
                filters["type_filters"] = {
                    "filters": {
                        "rarity": {"option": rarity_value}
                    }
                }
        
        # Add filters if any
        if filters:
            query["filters"] = filters
        
        return query
    
    def search(self, item: Item) -> Optional[TradeSearchResponse]:
        """
        Search for an item on PoE2 Trade with rate limiting and retry logic
        Returns TradeSearchResponse with search_id and URL, or None on failure
        """
        max_retries = 3
        retry_count = 0
        
        while retry_count < max_retries:
            self._rate_limit()
            
            query = self.build_search_query(item)
            request_body = {
                "query": query,
                "sort": {"price": "asc"}
            }
            
            league_encoded = quote(LEAGUE)
            url = f"{API_BASE_URL}/api/trade2/search/poe2/{league_encoded}"
            
            try:
                response = self.session.post(url, json=request_body, timeout=30)
                
                # Handle Cloudflare protection
                if response.status_code == 403:
                    print(f"Cloudflare protection detected (attempt {retry_count + 1}/{max_retries})")
                    retry_count += 1
                    time.sleep(2 * retry_count)  # Exponential backoff
                    continue
                
                # Handle invalid query (400) - use fallback
                if response.status_code == 400:
                    print(f"API returned 400 - Query may be invalid for PoE2 API")
                    print(f"Using fallback: direct search URL with item name")
                    
                    search_term = item.name or item.base_type or ""
                    if search_term:
                        fallback_url = f"https://www.pathofexile.com/trade2/search/poe2/{league_encoded}"
                        return TradeSearchResponse(
                            id="fallback",
                            url=fallback_url,
                            total=0,
                            result=[]
                        )
                    return None
                
                # Raise for other HTTP errors
                response.raise_for_status()
                
                # Parse successful response
                data = response.json()
                
                search_id = data.get("id")
                total = data.get("total", 0)
                result_ids = data.get("result", [])
                
                trade_url = f"https://www.pathofexile.com/trade2/search/poe2/{league_encoded}/{search_id}"
                
                return TradeSearchResponse(
                    id=search_id,
                    url=trade_url,
                    total=total,
                    result=result_ids
                )
            
            except requests.exceptions.HTTPError as e:
                if e.response.status_code == 429:
                    retry_after = int(e.response.headers.get("Retry-After", "60"))
                    print(f"Rate limited. Waiting {retry_after} seconds (attempt {retry_count + 1}/{max_retries})")
                    time.sleep(retry_after)
                    retry_count += 1
                    continue
                else:
                    print(f"HTTP Error: {e.response.status_code} - {e.response.text}")
                    retry_count += 1
                    time.sleep(2 * retry_count)  # Exponential backoff
                    continue
            
            except requests.exceptions.Timeout:
                print(f"Request timeout (attempt {retry_count + 1}/{max_retries})")
                retry_count += 1
                time.sleep(2 * retry_count)
                continue
            
            except Exception as e:
                print(f"Error searching trade: {str(e)}")
                retry_count += 1
                time.sleep(2 * retry_count)
                continue
        
        # All retries exhausted
        print(f"All {max_retries} retry attempts failed")
        return None
    
    def test_connection(self) -> bool:
        try:
            test_url = "https://www.pathofexile.com/trade2/search/poe2"
            response = self.session.get(test_url, timeout=10)
            return response.status_code == 200
        except Exception as e:
            print(f"Connection test failed: {e}")
            return False
    
    def get_trade_url(self, item: Item) -> Optional[str]:
        result = self.search(item)
        if result:
            return result.url
        return None
