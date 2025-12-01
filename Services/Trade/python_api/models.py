from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any


@dataclass
class Item:
    name: Optional[str] = None
    base_type: Optional[str] = None
    rarity: Optional[str] = None
    item_level: Optional[int] = None
    quality: Optional[int] = None
    sockets: Optional[int] = None
    links: Optional[int] = None
    corrupted: bool = False
    explicit_mods: List[str] = field(default_factory=list)
    implicit_mods: List[str] = field(default_factory=list)
    crafted_mods: List[str] = field(default_factory=list)


@dataclass
class TradeSearchRequest:
    query: Dict[str, Any]
    sort: Dict[str, str] = field(default_factory=lambda: {"price": "asc"})


@dataclass
class TradeSearchResponse:
    id: str
    url: str
    total: int
    result: List[str]
