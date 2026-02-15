# Polymarket Order Book & Volume Recorder

This repository contains high-frequency order book and volume data for the top 3 highest-volume active sports markets on Polymarket.

## Data Collection Details

### Markets Monitored
1. **Minnesota Wild NHL Stanley Cup 2026**
   - Question: "Will the Minnesota Wild win the 2026 NHL Stanley Cup?"
   - Trading Volume: $6,330,428.62
   - Condition ID: `0x0d082a85f48a5226b1205acdb6e95ead2fe373acabcf6c471f5895f86f42a276`

2. **Los Angeles Kings NHL Stanley Cup 2026**
   - Question: "Will the Los Angeles Kings win the 2026 NHL Stanley Cup?"
   - Trading Volume: $4,954,872.63
   - Condition ID: `0x3b6cdd4f72cef7f29ff7e054444095564dc582266b7230be3c2b5f194d89f37d`

3. **Colorado Avalanche NHL Stanley Cup 2026**
   - Question: "Will the Colorado Avalanche win the 2026 NHL Stanley Cup?"
   - Trading Volume: $1,389,159.56
   - Condition ID: `0xf8f63bb47b2a7c2e0c1be3cedf4075079b11c07476d76a9469065b0c4791961a`

### Collection Parameters
- **Start Time**: February 15, 2026 at 12:30 CST (04:30 UTC)
- **Duration**: 3600 seconds (1 hour per market)
- **Sampling Frequency**: 2 samples per second (every 0.5 seconds)
- **Total Data Points**: ~7,200 per market
- **Device**: OpenClaw monitoring system (Linux server)

### Data Structure
Each market recording is stored in a separate directory under `data/`:
```
data/
├── minnesota-wild-2026nhlstanleycup_YYYYMMDDTHHmmss/
│   ├── notes.md
│   └── ob_data.db
├── los-angeles-kings-2026nhlstanleycup_YYYYMMDDTHHmmss/
│   ├── notes.md
│   └── ob_data.db
└── colorado-avalanche-2026nhlstanleycup_YYYYMMDDTHHmmss/
    ├── notes.md
    └── ob_data.db
```

### Database Schema
The SQLite database (`ob_data.db`) contains two tables:

#### `pm_sports_market_1s`
- `ts_utc`: Timestamp (UTC)
- `market_id`: Market condition ID
- `volume_1s`: Volume traded in the last second
- `trades_1s`: Number of trades in the last second
- `best_bid_p`, `best_bid_sz`: Best bid price and size
- `best_ask_p`, `best_ask_sz`: Best ask price and size
- `depth_bid_Xc`, `depth_ask_Xc`: Market depth at X cents from best price
- `spread`: Bid-ask spread
- `ingest_ts_utc`: Data ingestion timestamp

#### `pm_sports_orderbook_top5_1s`
- `ts_utc`: Timestamp (UTC)
- `market_id`: Market condition ID
- `side`: "bid" or "ask"
- `level`: Level 1-5 in the order book
- `price`: Price at this level
- `size`: Size at this level
- `ingest_ts_utc`: Data ingestion timestamp

### Usage
To analyze the data, use any SQLite client or Python with sqlite3 module:

```python
import sqlite3
conn = sqlite3.connect('path/to/ob_data.db')
# Query market data
cursor = conn.execute("SELECT * FROM pm_sports_market_1s LIMIT 10")
rows = cursor.fetchall()
```

### Requirements
- Python 3.6+
- websocket-client
- requests

### License
MIT License