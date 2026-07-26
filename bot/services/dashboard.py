from bot.database import (
    get_favorites,
    get_alerts
)

from bot.services.market import get_market_prices



# ==================================
# CRYPTO DASHBOARD GENERATOR
# ==================================

def get_dashboard_text(user_id, language="en"):


    # User data

    favorites = get_favorites(
        user_id
    )


    alerts = get_alerts(
        user_id
    )


    # Market data

    market = get_market_prices()



    # Alert status

    alert_status = (
        "🟢 ON"
        if alerts
        else
        "🔴 OFF"
    )



    # ==============================
    # MARKET SECTION
    # ==============================


    if market:


        btc = market.get(
            "BTC",
            {}
        )


        eth = market.get(
            "ETH",
            {}
        )



        market_text = (

            "₿ Bitcoin (BTC)\n"
            f"💰 ${btc.get('price','N/A')}\n"
            f"📊 {btc.get('change','N/A')}%\n\n"


            "Ξ Ethereum (ETH)\n"
            f"💰 ${eth.get('price','N/A')}\n"
            f"📊 {eth.get('change','N/A')}%\n\n"

        )


    else:


        market_text = (
            "⚠️ Market data unavailable\n\n"
        )





    # ==============================
    # ARMENIAN
    # ==============================


    if language == "hy":


        return (

            "🚀 Crypto Alert Dashboard\n\n"

            "📊 Շուկայի տեսություն\n\n"

            f"{market_text}"

            "👤 User Stats\n"

            f"⭐ Ընտրյալներ: {len(favorites)}\n"

            f"🔔 Alert-ներ: {alert_status}"

        )





    # ==============================
    # RUSSIAN
    # ==============================


    elif language == "ru":


        return (

            "🚀 Crypto Alert Dashboard\n\n"

            "📊 Обзор рынка\n\n"

            f"{market_text}"

            "👤 Статистика\n"

            f"⭐ Избранное: {len(favorites)}\n"

            f"🔔 Алерты: {alert_status}"

        )





    # ==============================
    # ENGLISH
    # ==============================


    else:


        return (

            "🚀 Crypto Alert Dashboard\n\n"

            "📊 Market Overview\n\n"

            f"{market_text}"

            "👤 User Stats\n"

            f"⭐ Favorites: {len(favorites)}\n"

            f"🔔 Alerts: {alert_status}"

        )