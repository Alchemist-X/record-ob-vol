import requests
import sys
sys.path.append('/home/admin/.openclaw/workspace/1s-OB-Vol')
import config

# 检查配置中的市场是否活跃
url = f'{config.GAMMA_API_URL}/markets'
resp = requests.get(url, params={'conditionId': config.CONDITION_ID})
if resp.status_code == 200:
    markets = resp.json()
    if markets:
        market = markets[0]
        print('Market found:')
        print(f'Question: {market.get("question", "N/A")}')
        print(f'Active: {market.get("active", False)}')
        print(f'Closed: {market.get("closed", True)}')
        print(f'Volume: ${market.get("volumeNum", 0):,.2f}')
        print(f'Category: {market.get("category", "N/A")}')
    else:
        print('No market found with the configured condition ID')
else:
    print(f'API error: {resp.status_code}')