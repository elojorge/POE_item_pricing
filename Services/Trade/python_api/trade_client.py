import cloudscraper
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
        query = {
            "status": {"option": "any"}
        }
        
        if item.name or item.base_type:
            query["term"] = item.name or item.base_type
        
        filters = {}
        
        if item.rarity:
            rarity_map = {
                "normal": "normal",
                "magic": "magic", 
                "rare": "rare",
                "unique": "unique"
            }
            rarity_value = rarity_map.get(item.rarity.lower(), "unique")
            
            if "type_filters" not in filters:
                filters["type_filters"] = {"filters": {}}
            filters["type_filters"]["filters"]["rarity"] = {"option": rarity_value}
        
        if item.item_level is not None:
            if "misc_filters" not in filters:
                filters["misc_filters"] = {"filters": {}}
            filters["misc_filters"]["filters"]["ilvl"] = {
                "min": item.item_level - 2,
                "max": item.item_level + 2
            }
        
        if item.quality is not None and item.quality > 0:
            if "misc_filters" not in filters:
                filters["misc_filters"] = {"filters": {}}
            filters["misc_filters"]["filters"]["quality"] = {
                "min": item.quality
            }
        
        if item.corrupted:
            if "misc_filters" not in filters:
                filters["misc_filters"] = {"filters": {}}
            filters["misc_filters"]["filters"]["corrupted"] = {"option": "true"}
        
        if item.links is not None and item.links > 0:
            if "socket_filters" not in filters:
                filters["socket_filters"] = {"filters": {}}
            filters["socket_filters"]["filters"]["links"] = {
                "min": item.links
            }
        
        if item.sockets is not None and item.sockets > 0:
            if "socket_filters" not in filters:
                filters["socket_filters"] = {"filters": {}}
            filters["socket_filters"]["filters"]["sockets"] = {
                "min": item.sockets
            }
        
        if filters:
            query["filters"] = filters
        
        return query
    
    def search(self, item: Item) -> Optional[TradeSearchResponse]:
        self._rate_limit()
        
        query = self.build_search_query(item)
        request_body = {
            "query": query,
            "sort": {"price": "asc"}
        }
        
        league_encoded = quote(LEAGUE)
        url = f"{API_BASE_URL}/{league_encoded}"
        
        try:
            response = self.session.post(url, json=request_body, timeout=30)
            
            if response.status_code == 403:
                print("Cloudflare protection detected, retrying...")
                time.sleep(2)
                response = self.session.post(url, json=request_body, timeout=30)
            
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
            
            response.raise_for_status()
            
            data = response.json()
            
            search_id = data.get("id")
            total = data.get("total", 0)
            result_ids = data.get("result", [])
            
            trade_url = f"https://www.pathofexile.com/trade/search/poe2/{league_encoded}/{search_id}"
            
            return TradeSearchResponse(
                id=search_id,
                url=trade_url,
                total=total,
                result=result_ids
            )
        
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:
                retry_after = e.response.headers.get("Retry-After", "60")
                print(f"Rate limited. Retry after {retry_after} seconds.")
            else:
                print(f"HTTP Error: {e.response.status_code} - {e.response.text}")
            return None
        
        except Exception as e:
            print(f"Error searching trade: {str(e)}")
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
