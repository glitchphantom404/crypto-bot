import requests

def get_price(symbol):
    symbol = symbol.upper() + "USDT"

    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"

    response = requests.get(url)
    data = response.json()

    print(data)

    if "price" not in data:
        return "Coin not found"

    return data["price"]