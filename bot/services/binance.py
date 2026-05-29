import requests


def get_price(symbol):

    symbol = symbol.upper()

    # Search coins
    search_url = "https://api.coingecko.com/api/v3/search"

    response = requests.get(
        search_url,
        params={"query": symbol}
    )

    data = response.json()

    coins = data.get("coins", [])

    coin_id = None

    # Գտնում ենք ճիշտ symbol-ը
    for coin in coins:

        if coin["symbol"].upper() == symbol:
            coin_id = coin["id"]
            break

    # Եթե coin չկա
    if not coin_id:
        return None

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