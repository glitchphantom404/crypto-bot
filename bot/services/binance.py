import requests


def get_price(symbol):

    symbol = symbol.upper()

    # Եթե user-ը USDT չի գրել
    if not symbol.endswith("USDT"):
        symbol += "USDT"

    url = "https://api.binance.com/api/v3/ticker/price"

    params = {
        "symbol": symbol
    }

    response = requests.get(url, params=params)

    data = response.json()

    print(data)

    # Եթե error կա
    if "price" not in data:
        return None

    return float(data["price"])