import cloudscraper
import requests
import time
import sys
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
    
    def map_mod_to_stat_filter(self, mod_text: str) -> Optional[Dict[str, Any]]:
        """
        Map mod text to stat filter for PoE2 Trade API
        
        Returns dict with 'id' and 'value' for stats array filters
        Example: "+50 to Maximum Life" -> {"id": "pseudo.pseudo_total_life", "value": {"min": 50}}
        """
        if not mod_text:
            return None
        
        mod_lower = mod_text.lower()
        
        # Common stat ID mappings (pseudo stats preferred as they're more general)
        stat_mappings = {
            # Life
            "maximum life": "pseudo.pseudo_total_life",
            "to maximum life": "pseudo.pseudo_total_life",
            "life regeneration": "explicit.stat_3325883026",
            
            # Mana
            "maximum mana": "pseudo.pseudo_total_mana",
            "to maximum mana": "pseudo.pseudo_total_mana",
            "mana regeneration": "explicit.stat_789117908",
            
            # Energy Shield
            "maximum energy shield": "pseudo.pseudo_total_energy_shield",
            "to maximum energy shield": "pseudo.pseudo_total_energy_shield",
            "increased energy shield": "pseudo.pseudo_increased_energy_shield",
            
            # Resistances (pseudo stats sum all sources)
            "cold resistance": "pseudo.pseudo_total_cold_resistance",
            "fire resistance": "pseudo.pseudo_total_fire_resistance",
            "lightning resistance": "pseudo.pseudo_total_lightning_resistance",
            
            # Damage - Spell
            "increased spell damage": "explicit.stat_2974417149",
            "increased cold damage": "explicit.stat_3291658075",
            "increased fire damage": "explicit.stat_3962278098",
            "increased lightning damage": "explicit.stat_1133016593",
            
            # Damage - Physical/Attack
            "increased physical damage": "explicit.stat_1509134228",
            "physical damage to attacks": "explicit.stat_3032590688",
            
            # Cast/Attack Speed
            "increased cast speed": "explicit.stat_2891184298",
            "increased attack speed": "explicit.stat_210067635",
            
            # Critical
            "increased critical hit chance": "explicit.stat_737908626",
            "critical hit chance for spells": "explicit.stat_737908626",
        }
        
        # Find matching stat ID
        stat_id = None
        for key, id_value in stat_mappings.items():
            if key in mod_lower:
                stat_id = id_value
                break
        
        if not stat_id:
            return None
        
        # Extract numeric value from mod text
        import re
        numbers = re.findall(r'[-+]?\d+(?:\.\d+)?', mod_text)
        
        if not numbers:
            # No value found, search for any item with this stat
            return {"id": stat_id}
        
        # Use first number as min value
        value = float(numbers[0])
        
        return {
            "id": stat_id,
            "value": {"min": int(value)}
        }
    
    def build_search_query(self, item: Item) -> Dict[str, Any]:
        """
        Build query: name OR type, rarity, stats (explicit/implicit mods)
        
        IMPORTANT NOTES:
        - Using name AND type together causes 400 "Unknown item base type" error
        - For Uniques: use name only (e.g., "name": "Slitherpinch")
        - For Rares/Magic: use type only (e.g., "type": "Ashen Staff")
        - Base type names must match exactly from /api/trade2/data/items
        - Mods are mapped to stat IDs for filtering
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
        
        # Process mods to stat filters
        stat_filters = []
        
        # Process explicit mods
        for mod_text in item.explicit_mods:
            filter_dict = self.map_mod_to_stat_filter(mod_text)
            if filter_dict:
                stat_filters.append(filter_dict)
        
        # Process implicit mods
        for mod_text in item.implicit_mods:
            filter_dict = self.map_mod_to_stat_filter(mod_text)
            if filter_dict:
                stat_filters.append(filter_dict)
        
        # Add stats array (required)
        if stat_filters:
            query["stats"] = [{"type": "and", "filters": stat_filters}]
        else:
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
                
                if response.status_code == 403:
                    sys.stderr.write(f"Cloudflare protection detected (attempt {retry_count + 1}/{max_retries})\n")
                    retry_count += 1
                    time.sleep(2 * retry_count)
                    continue
                
                if response.status_code == 400:
                    sys.stderr.write(f"API returned 400 - Query may be invalid for PoE2 API\n")
                    sys.stderr.write(f"Using fallback: direct search URL with item name\n")
                    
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
                    sys.stderr.write(f"Rate limited. Waiting {retry_after} seconds (attempt {retry_count + 1}/{max_retries})\n")
                    time.sleep(retry_after)
                    retry_count += 1
                    continue
                else:
                    sys.stderr.write(f"HTTP Error: {e.response.status_code} - {e.response.text}\n")
                    retry_count += 1
                    time.sleep(2 * retry_count)  # Exponential backoff
                    continue
            
            except requests.exceptions.Timeout:
                sys.stderr.write(f"Request timeout (attempt {retry_count + 1}/{max_retries})\n")
                retry_count += 1
                time.sleep(2 * retry_count)
                continue
            
            except Exception as e:
                sys.stderr.write(f"Error searching trade: {str(e)}\n")
                retry_count += 1
                time.sleep(2 * retry_count)
                continue
        
        sys.stderr.write(f"All {max_retries} retry attempts failed\n")
        return None
    
    def test_connection(self) -> bool:
        try:
            test_url = "https://www.pathofexile.com/trade2/search/poe2"
            response = self.session.get(test_url, timeout=10)
            return response.status_code == 200
        except Exception as e:
            sys.stderr.write(f"Connection test failed: {e}\n")
            return False
    
    def get_trade_url(self, item: Item) -> Optional[str]:
        result = self.search(item)
        if result:
            return result.url
        return None
