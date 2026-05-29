import httpx

BASE_URL = "https://api.binance.com"


async def get_price(symbol: str):
    url = f"{BASE_URL}/api/v3/ticker/price?symbol={symbol}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    data = response.json()

    print(data)
    return data.get("price", "Price not found")