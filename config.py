import os

CLOB_REST_URL = "https://clob.polymarket.com"
CLOB_WSS_URL = "wss://ws-subscriptions-clob.polymarket.com"
GAMMA_API_URL = "https://gamma-api.polymarket.com"

# Using the existing LOL market from the repository
EVENT_SLUG = "minnesota-wild-2026-nhl-stanley-cup"

CONDITION_ID = "0x0d082a85f48a5226b1205acdb6e95ead2fe373acabcf6c471f5895f86f42a276"
TOKEN_ID_YES = "52393600221905688380980180540161090876971894580569515967716227210336633318551"
TOKEN_ID_NO = "21431572216384228534336063536634350950418274877940611814171622998125116043513"
MARKET_ID = CONDITION_ID

RECORD_DURATION_SECONDS = int(os.getenv("RECORD_DURATION", "3600"))
POLL_INTERVAL = 0.5  # 每秒2次

DATA_ROOT = os.path.join(os.path.dirname(__file__), "data")

DEPTH_CENTS = [1, 5, 10, 15]
TOP_LEVELS = 5
