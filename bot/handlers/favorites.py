from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder


from bot.database import (
    get_favorites,
    remove_favorite,
    get_language,
    add_favorite
)


from bot.services.binance import get_coin_info

from bot.states.favorite_state import FavoriteState

from bot.texts import TEXTS


router = Router()



# =========================
# KEYBOARD
# =========================


def favorites_keyboard(coins):

    keyboard = InlineKeyboardBuilder()


    for coin in coins:

        keyboard.button(
            text=f"❌ Remove {coin}",
            callback_data=f"remove_{coin}"
        )


    keyboard.button(
        text="➕ Add Coin",
        callback_data="add_favorite"
    )


    keyboard.button(
        text="⬅️ Back",
        callback_data="back_menu"
    )


    keyboard.adjust(1)


    return keyboard.as_markup()



# =========================
# SHOW FAVORITES
# =========================


@router.callback_query(
    F.data == "favorites"
)
async def favorites_button(
    callback: CallbackQuery
):


    user_id = callback.from_user.id


    language = get_language(
        user_id
    )


    coins = get_favorites(
        user_id
    )


    if not coins:


        await callback.message.edit_text(
            TEXTS[language]["no_favorites"],
            reply_markup=favorites_keyboard([])
        )


        await callback.answer()

        return



    text = (
        f"⭐ {TEXTS[language]['your_favorites']}\n\n"
    )



    for coin in coins:


        info = get_coin_info(
            coin
        )


        if info:


            price = info["price"]

            change = info["change"]


            emoji = (
                "📈"
                if change >= 0
                else "📉"
            )


            text += (
                f"🪙 {coin}\n"
                f"💰 ${price}\n"
                f"{emoji} {change}%\n\n"
            )


        else:


            text += (
                f"🪙 {coin}\n"
                "❌ Data unavailable\n\n"
            )



    await callback.message.edit_text(
        text,
        reply_markup=favorites_keyboard(coins)
    )


    await callback.answer()



# =========================
# REMOVE FAVORITE
# =========================


@router.callback_query(
    F.data.startswith("remove_")
)
async def remove_favorite_button(
    callback: CallbackQuery
):


    coin = callback.data.split(
        "_",
        1
    )[1]



    remove_favorite(
        callback.from_user.id,
        coin
    )



    await callback.answer(
        f"❌ {coin} removed"
    )



    coins = get_favorites(
        callback.from_user.id
    )



    if coins:


        await callback.message.edit_text(
            "⭐ Favorites updated",
            reply_markup=favorites_keyboard(coins)
        )


    else:


        await callback.message.edit_text(
            "⭐ No favorites yet",
            reply_markup=favorites_keyboard([])
        )



# =========================
# ADD FAVORITE START
# =========================


@router.callback_query(
    F.data == "add_favorite"
)
async def add_favorite_button(
    callback: CallbackQuery,
    state: FSMContext
):


    await state.set_state(
        FavoriteState.waiting_for_coin
    )


    await callback.message.answer(
        "➕ Send coin symbol\n\nExample:\nBTC"
    )


    await callback.answer()



# =========================
# SAVE FAVORITE
# =========================


@router.message(
    FavoriteState.waiting_for_coin
)
async def save_favorite_coin(
    message: Message,
    state: FSMContext
):


    coin = message.text.upper()



    info = get_coin_info(
        coin
    )


    if not info:


        await message.answer(
            "❌ Coin not found\nTry BTC, ETH, SOL..."
        )

        return



    add_favorite(
        message.from_user.id,
        coin
    )


    await state.clear()



    await message.answer(
        f"✅ {coin} added to favorites"
    )