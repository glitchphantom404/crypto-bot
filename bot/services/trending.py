import requests


def get_trending_coins():

    trending_url = "https://api.coingecko.com/api/v3/search/trending"

    response = requests.get(trending_url)

    if response.status_code != 200:
        return []

    data = response.json()

    coins = []

    for item in data["coins"][:5]:

        coin = item["item"]

        coin_id = coin["id"]

        price_url = (
            f"https://api.coingecko.com/api/v3/simple/price"
            f"?ids={coin_id}&vs_currencies=usd"
            f"&include_24hr_change=true"
        )

        price_response = requests.get(price_url)

        price_data = price_response.json()

        coin_info = price_data.get(coin_id, {})

        coins.append({
            "name": coin["name"],
            "symbol": coin["symbol"].upper(),
            "rank": coin.get("market_cap_rank"),
            "price": coin_info.get("usd"),
            "change": coin_info.get("usd_24h_change")
        })

    return coins