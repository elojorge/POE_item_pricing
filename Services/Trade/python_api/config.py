import os
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = "https://www.pathofexile.com/api/trade/search/poe2"
LEAGUE = "Rise of the Abyssal"
USER_AGENT = "PoE2TradeAPI/1.0.0 (contact: your-email@example.com)"

HEADERS = {
    "User-Agent": USER_AGENT,
    "Content-Type": "application/json"
}
