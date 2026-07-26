from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.database import (
    add_alert,
    get_user_alerts,
    delete_alert
)


router = Router()



@router.message(Command("alert"))
async def alert_command(message: Message):

    args = message.text.split()

    if len(args) != 3:
        await message.answer(
            "❌ Example:\n"
            "/alert BTC 100000"
        )
        return


    coin = args[1].upper()

    try:
        price = float(args[2])

    except:
        await message.answer(
            "❌ Invalid price"
        )
        return


    add_alert(
        message.from_user.id,
        coin,
        price
    )


    await message.answer(
        f"✅ Alert created\n\n"
        f"🪙 {coin}\n"
        f"🎯 ${price}"
    )





@router.message(Command("myalerts"))
async def my_alerts(message: Message):

    alerts = get_user_alerts(
        message.from_user.id
    )


    if not alerts:

        await message.answer(
            "You have no alerts"
        )
        return


    text = "🔔 Your alerts:\n\n"


    for alert in alerts:

        text += (
            f"ID: {alert[0]}\n"
            f"🪙 {alert[1]}\n"
            f"🎯 ${alert[2]}\n\n"
        )


    await message.answer(text)





@router.message(Command("deletealert"))
async def delete_alert_command(message: Message):

    args = message.text.split()


    if len(args) != 2:

        await message.answer(
            "Example:\n/deletealert 1"
        )

        return


    delete_alert(
        message.from_user.id,
        int(args[1])
    )


    await message.answer(
        "✅ Alert deleted"
    )