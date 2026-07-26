import requests



def get_price(symbol):

    info = get_coin_info(symbol)

    if info:
        return info["price"]

    return None




def get_coin_info(symbol):

    symbol = symbol.upper()

    pair = f"{symbol}USDT"


    url = "https://api.binance.com/api/v3/ticker/24hr"


    try:

        response = requests.get(
            url,
            params={
                "symbol": pair
            },
            timeout=10
        )


        data = response.json()


        # Եթե Binance-ում չկա
        if "code" in data:
            return None



        return {

            "name": symbol,

            "price": float(
                data["lastPrice"]
            ),


            "change": round(
                float(
                    data["priceChangePercent"]
                ),
                2
            )

        }


    except Exception as e:

        print("Binance error:", e)

        return None