import asyncio

from bot.database import (
    get_all_alerts,
    delete_alert
)

from bot.services.binance import get_coin_info



async def start_alert_checker(bot):

    while True:

        alerts = get_all_alerts()


        for alert in alerts:

            alert_id = alert[0]
            user_id = alert[1]
            coin = alert[2]
            target = alert[3]


            data = get_coin_info(coin)


            if not data:
                continue


            price = data["price"]


            if price >= target:


                await bot.send_message(
                    user_id,
                    f"🔔 PRICE ALERT!\n\n"
                    f"🪙 {coin}\n"
                    f"Current: ${price}\n"
                    f"Target: ${target}"
                )


                delete_alert(
                    user_id,
                    alert_id
                )


        await asyncio.sleep(10)