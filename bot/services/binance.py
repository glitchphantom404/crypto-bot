import requests


def get_price(symbol):

    symbol = symbol.lower()

    # Search coin
    search_url = "https://api.coingecko.com/api/v3/search"

    search_response = requests.get(
        search_url,
        params={"query": symbol}
    )

    search_data = search_response.json()

    coins = search_data.get("coins")

    # Եթե coin չգտնվեց
    if not coins:
        return None

    # Առաջին գտնված coin
    coin_id = coins[0]["id"]

    # Price request
    price_url = "https://api.coingecko.com/api/v3/simple/price"

    price_response = requests.get(
        price_url,
        params={
            "ids": coin_id,
            "vs_currencies": "usd"
        }
    )

    price_data = price_response.json()

    print(price_data)

    if coin_id not in price_data:
        return None

    return price_data[coin_id]["usd"]