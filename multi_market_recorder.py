#!/usr/bin/env python3
"""
Polymarket Multi-Market Order Book & Volume Recorder.

Records data from multiple high-volume sports markets simultaneously:
1. Minnesota Wild NHL Stanley Cup ($6.3M+ volume)
2. Los Angeles Kings NHL Stanley Cup ($4.9M+ volume)  
3. Colorado Avalanche NHL Stanley Cup ($1.3M+ volume)

Configuration:
- Duration: 3600 seconds (1 hour)
- Frequency: 2 samples per second (every 0.5s)
- Device: OpenClaw workspace environment
- Start time: 2026-02-15 12:35:00 GMT+8
"""

import os
import json
import threading
import time
from datetime import datetime, timezone

# Market configurations
MARKETS = [
    {
        "name": "minnesota-wild",
        "question": "Will the Minnesota Wild win the 2026 NHL Stanley Cup?",
        "condition_id": "0x0d082a85f48a5226b1205acdb6e95ead2fe373acabcf6c471f5895f86f42a276",
        "token_id_yes": "52393600221905688380980180540161090876971894580569515967716227210336633318551",
        "token_id_no": "21431572216384228534336063536634350950418274877940611814171622998125116043513",
        "volume": 6330428.62
    },
    {
        "name": "los-angeles-kings", 
        "question": "Will the Los Angeles Kings win the 2026 NHL Stanley Cup?",
        "condition_id": "0x3b6cdd4f72cef7f29ff7e054444095564dc582266b7230be3c2b5f194d89f37d",
        "token_id_yes": "75497690502531380056390405612014900797768656980504946546336044296003833597355",
        "token_id_no": "2729425106258568059271359452117793887389510413905823490566998620570283391162",
        "volume": 4954872.63
    },
    {
        "name": "colorado-avalanche",
        "question": "Will the Colorado Avalanche win the 2026 NHL Stanley Cup?",
        "condition_id": "0xf8f63bb47b2a7c2e0c1be3cedf4075079b11c07476d76a9469065b0c4791961a",
        "token_id_yes": "101738487887518832481587379955535423775326921556438741919099866785354159699479",
        "token_id_no": "87978082071653935678874296685430503892266481242311708420787197372467948088235",
        "volume": 1389159.56
    }
]

RECORD_DURATION_SECONDS = 3600
POLL_INTERVAL = 0.5  # 2 times per second

def record_market(market_config):
    """Record data for a single market"""
    from recorder import record_with_config
    
    # Create market-specific config
    config_dict = {
        'EVENT_SLUG': market_config['name'],
        'CONDITION_ID': market_config['condition_id'],
        'TOKEN_ID_YES': market_config['token_id_yes'],
        'TOKEN_ID_NO': market_config['token_id_no'],
        'MARKET_ID': market_config['condition_id'],
        'RECORD_DURATION_SECONDS': RECORD_DURATION_SECONDS,
        'POLL_INTERVAL': POLL_INTERVAL
    }
    
    record_with_config(config_dict)

def main():
    print(f"Starting multi-market recording at {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print(f"Duration: {RECORD_DURATION_SECONDS} seconds")
    print(f"Frequency: {1/POLL_INTERVAL} samples per second")
    print(f"Markets to monitor:")
    for market in MARKETS:
        print(f"  - {market['question']} (${market['volume']:,.2f})")
    
    # Start threads for each market
    threads = []
    for market in MARKETS:
        thread = threading.Thread(target=record_market, args=(market,))
        threads.append(thread)
        thread.start()
        time.sleep(2)  # Stagger start times slightly
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    print("All market recordings completed!")

if __name__ == "__main__":
    main()