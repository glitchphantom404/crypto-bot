import requests


def get_market_prices():

    url = (
        "https://api.coingecko.com/api/v3/simple/price"
        "?ids=bitcoin,ethereum"
        "&vs_currencies=usd"
        "&include_24hr_change=true"
    )


    try:

        response = requests.get(
            url,
            timeout=10
        )


        response.raise_for_status()


        data = response.json()


        return {

            "BTC": {
                "price": data["bitcoin"]["usd"],
                "change": round(
                    data["bitcoin"].get(
                        "usd_24h_change",
                        0
                    ),
                    2
                )
            },


            "ETH": {
                "price": data["ethereum"]["usd"],
                "change": round(
                    data["ethereum"].get(
                        "usd_24h_change",
                        0
                    ),
                    2
                )
            }

        }


    except requests.exceptions.RequestException:

        print(
            "❌ CoinGecko API connection error"
        )

        return None


    except Exception as e:

        print(
            "❌ Market error:",
            e
        )

        return None