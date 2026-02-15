import requests

# 获取体育相关的标签
sports_tags = requests.get('https://gamma-api.polymarket.com/sports').json()
print('Sports tags found:', len(sports_tags))
for tag in sports_tags[:5]:
    print(f'- {tag.get("name", "N/A")} (ID: {tag.get("id", "N/A")})')

# 使用体育标签获取活跃市场
if sports_tags:
    first_sport_id = sports_tags[0].get('id')
    markets_url = f'https://gamma-api.polymarket.com/markets?tag_id={first_sport_id}&closed=false&limit=10'
    markets = requests.get(markets_url).json()
    print(f'\nActive markets for sport ID {first_sport_id}:', len(markets))
    for market in markets:
        print(f'- {market["question"]} - ${market.get("volumeNum", 0):,.2f}')