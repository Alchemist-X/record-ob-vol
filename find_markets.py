import requests
import json

# 获取所有市场数据
markets = requests.get('https://gamma-api.polymarket.com/markets').json()

# 筛选未结算且交易量>1M的市场
active_high_volume = []
for m in markets:
    volume = m.get('volumeNum', 0)
    closed = m.get('closed', False)
    active = m.get('active', False)
    
    if not closed and active and volume > 1000000:
        active_high_volume.append({
            'question': m['question'],
            'volume': volume,
            'category': m.get('category', ''),
            'conditionId': m['conditionId'],
            'clobTokenIds': m.get('clobTokenIds', '[]'),
            'slug': m.get('slug', '')
        })

print(f'找到 {len(active_high_volume)} 个未结算且交易量>1M的市场:')
for i, market in enumerate(active_high_volume[:5], 1):
    print(f'{i}. {market["question"]}')
    print(f'   交易量: ${market["volume"]:,.2f}')
    print(f'   类别: {market["category"]}')
    print(f'   Condition ID: {market["conditionId"]}')
    print()