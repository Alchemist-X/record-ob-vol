import requests

markets = requests.get('https://gamma-api.polymarket.com/markets').json()

# 降低门槛到100K查看是否有活跃市场
active_markets = []
for m in markets:
    volume = m.get('volumeNum', 0)
    closed = m.get('closed', False)
    active = m.get('active', False)
    
    if not closed and active and volume > 100000:
        active_markets.append(m)

print('Found', len(active_markets), 'active markets with volume > 100K:')
for i, market in enumerate(active_markets[:10]):
    print(f'{i+1}. {market["question"]} - ${market["volumeNum"]:,.2f} ({market.get("category", "N/A")})')