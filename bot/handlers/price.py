from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.services.binance import get_price

router = Router()


@router.message(Command("price"))
async def price_handler(message: Message):

    try:
        parts = message.text.split()

        # Եթե user-ը coin չի գրել
        if len(parts) < 2:
            await message.answer(
                "Usage: /price BTC"
            )
            return

        symbol = parts[1]

        # Binance price
        price = get_price(symbol)

        # Եթե coin չի գտնվել
        if price == "Coin not found":
            await message.answer(
                "❌ Coin not found"
            )
            return

        # Success response
        await message.answer(
            f"💰 {symbol.upper()} price: {price}$"
        )

    except Exception as e:

        await message.answer(
            f"ERROR: {e}"
        )