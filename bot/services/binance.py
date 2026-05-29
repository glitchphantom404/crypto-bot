import requests


def get_price(symbol):

    symbol = symbol.lower()

    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "ids": symbol,
        "vs_currencies": "usd"
    }

    response = requests.get(url, params=params)

    data = response.json()

    print(data)

    if symbol not in data:
        return None

    return data[symbol]["usd"]import requests


COINS = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "SOL": "solana",
    "DOGE": "dogecoin",
    "XRP": "ripple"
}


def get_price(symbol):

    symbol = symbol.upper()

    if symbol not in COINS:
        return None

    coin_id = COINS[symbol]

    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "ids": coin_id,
        "vs_currencies": "usd"
    }

    response = requests.get(url, params=params)

    data = response.json()

    print(data)

    return data[coin_id]["usd"]