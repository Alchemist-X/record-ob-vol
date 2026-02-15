import requests

markets = requests.get('https://gamma-api.polymarket.com/markets').json()

# 查看所有活跃市场（不设交易量门槛）
active_markets = []
for m in markets:
    closed = m.get('closed', False)
    active = m.get('active', False)
    
    if not closed and active:
        active_markets.append(m)

print('Found', len(active_markets), 'total active markets:')
for i, market in enumerate(active_markets[:10]):
    volume = m.get('volumeNum', 0)
    category = m.get('category', 'N/A')
    print(f'{i+1}. {market["question"]} - ${volume:,.2f} ({category})')