import requests
import time
from typing import Optional, Dict, Any
from urllib.parse import quote
from models import Item, TradeSearchRequest, TradeSearchResponse
from config import API_BASE_URL, LEAGUE, HEADERS


class PoE2TradeClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        self.last_request_time = 0
        self.min_request_interval = 1.0
    
    def _rate_limit(self):
        elapsed = time.time() - self.last_request_time
        if elapsed < self.min_request_interval:
            time.sleep(self.min_request_interval - elapsed)
        self.last_request_time = time.time()
    
    def build_search_query(self, item: Item) -> Dict[str, Any]:
        query = {
            "status": {"option": "online"},
            "stats": [{"type": "and", "filters": []}]
        }
        
        filters = {}
        
        if item.name:
            query["name"] = item.name
        
        if item.base_type:
            query["type"] = item.base_type
        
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
        
        print(f"Request URL: {url}")
        print(f"Request Body: {request_body}")
        print()
        
        try:
            response = self.session.post(url, json=request_body)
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
    
    def get_trade_url(self, item: Item) -> Optional[str]:
        result = self.search(item)
        if result:
            return result.url
        return None
