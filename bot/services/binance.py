import requests


def get_price(symbol):

    symbol = symbol.upper()

    # Եթե USDT չկա
    if not symbol.endswith("USDT"):
        symbol += "USDT"

    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"

    response = requests.get(url)

    data = response.json()

    print(data)

    # Եթե coin չկա
    if "price" not in data:
        return "Coin not found"

    return data["price"]