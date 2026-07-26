import requests


def search_coin(symbol):

    symbol = symbol.lower()

    # Search coin
    url = "https://api.coingecko.com/api/v3/search"

    response = requests.get(
        url,
        params={"query": symbol}
    )

    data = response.json()

    if not data["coins"]:
        return None


    # գտնում ենք ամենաբարձր rank ունեցողը
    coin = sorted(
        data["coins"],
        key=lambda x: x.get("market_cap_rank") or 999999
    )[0]


    coin_id = coin["id"]


    # Get details
    price_url = (
        "https://api.coingecko.com/api/v3/coins/markets"
    )

    result = requests.get(
        price_url,
        params={
            "vs_currency": "usd",
            "ids": coin_id,
            "price_change_percentage": "24h"
        }
    ).json()


    if not result:
        return None


    c = result[0]


    change = c.get(
        "price_change_percentage_24h"
    )


    if change is None:
        trend = "❓ Unknown"

    elif change >= 5:
        trend = "🔥 Strong Trend"

    elif change > 0:
        trend = "📈 Rising"

    elif change < 0:
        trend = "📉 Falling"

    else:
        trend = "➖ Stable"


    return {
        "name": c["name"],
        "symbol": c["symbol"].upper(),
        "price": c["current_price"],
        "change": change,
        "rank": c["market_cap_rank"],
        "market_cap": c["market_cap"],
        "trend": trend
    }