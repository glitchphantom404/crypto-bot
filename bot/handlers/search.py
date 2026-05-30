from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from bot.services.binance import get_price
from bot.states.search_state import SearchState

router = Router()


@router.message(SearchState.waiting_for_coin)
async def process_coin_name(
    message: Message,
    state: FSMContext
):

    coin = message.text

    price = get_price(coin)

    if price is None:

        await message.answer(
            "❌ Coin not found"
        )

    else:

        await message.answer(
            f"🪙 {coin.upper()}\n\n"
            f"💰 Price: ${price}"
        )

    await state.clear()