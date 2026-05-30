import requests


def get_price(symbol):

    symbol = symbol.upper()

    # Search API
    search_url = "https://api.coingecko.com/api/v3/search"

    response = requests.get(
        search_url,
        params={"query": symbol}
    )

    data = response.json()

    coins = data.get("coins", [])

    if not coins:
        return None

    coin_id = None

    # Exact symbol match
    matching_coins = [
        coin for coin in coins
        if coin["symbol"].upper() == symbol
    ]

    if matching_coins:
        # Ամենաբարձր market cap rank coin-ը
        matching_coins.sort(
            key=lambda x: x.get("market_cap_rank") or 999999
        )

        coin_id = matching_coins[0]["id"]

    else:
        coins.sort(
        key=lambda x: x.get("market_cap_rank") or 999999
    )

    coin_id = coins[0]["id"]

    # Price API
    price_url = "https://api.coingecko.com/api/v3/simple/price"

    price_response = requests.get(
        price_url,
        params={
            "ids": coin_id,
            "vs_currencies": "usd"
        }
    )

    price_data = price_response.json()
    print("COIN ID:", coin_id)
    print(price_data)

    if coin_id not in price_data:
        return None

    return price_data[coin_id]["usd"]