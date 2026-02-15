import requests

# 获取高交易量体育市场的详细信息
markets = requests.get('https://gamma-api.polymarket.com/markets?tag_id=1&closed=false&limit=20').json()

# 找到交易量>1M的市场
high_volume_markets = []
for market in markets:
    volume = market.get('volumeNum', 0)
    if volume > 1000000:
        high_volume_markets.append(market)

print(f'Found {len(high_volume_markets)} markets with volume > 1M:')
for market in high_volume_markets:
    print(f'Question: {market["question"]}')
    print(f'Volume: ${market["volumeNum"]:,.2f}')
    print(f'Condition ID: {market["conditionId"]}')
    print(f'CLOB Token IDs: {market.get("clobTokenIds", "N/A")}')
    print(f'Category: {market.get("category", "N/A")}')
    print('---')