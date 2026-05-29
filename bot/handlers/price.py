from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.services.binance import get_price

router = Router()


@router.message(Command("price"))
async def price_handler(message: Message):

    try:
        parts = message.text.split()

        symbol = parts[1].upper()

        data = await get_price(symbol)

        price = data["price"]

        await message.answer(
            f"💰 {symbol} price: {price}"
        )

    except Exception as e:

        await message.answer(
            f"ERROR: {e}"
        )