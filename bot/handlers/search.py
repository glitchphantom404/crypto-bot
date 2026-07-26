from aiogram import Router
from aiogram.types import Message, InlineKeyboardButton
from aiogram.fsm.context import FSMContext

from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.services.binance import get_price
from bot.states.search_state import SearchState
from bot.database import add_favorite

router = Router()


@router.message(SearchState.waiting_for_coin)
async def process_coin_name(
    message: Message,
    state: FSMContext
):

    coin = message.text.strip().upper()


    price = get_price(coin)


    if price is None:

        await message.answer(
            "❌ Coin not found"
        )

        await state.clear()
        return



    keyboard = InlineKeyboardBuilder()


    keyboard.add(
        InlineKeyboardButton(
            text="⭐ Add Favorite",
            callback_data=f"fav_{coin}"
        )
    )


    await message.answer(
        f"""
🪙 <b>{coin}</b>

💰 Price:
${price}

Choose action:
""",
        parse_mode="HTML",
        reply_markup=keyboard.as_markup()
    )


    await state.clear()