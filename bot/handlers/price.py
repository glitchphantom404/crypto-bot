from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.services.binance import get_price

router = Router()


@router.message(Command("price"))
async def price_handler(message: Message):

    try:
        parts = message.text.split()

        if len(parts) < 2:
            await message.answer(
                "Usage: /price BTC"
            )
            return

        symbol = parts[1]

        price = get_price(symbol)

        if price is None:
            await message.answer(
                "❌ Coin not found"
            )
            return

        await message.answer(
            f"💰 {symbol.upper()} price: ${price:,.2f}"
        )

    except Exception as e:

        await message.answer(
            f"ERROR: {e}"
        )