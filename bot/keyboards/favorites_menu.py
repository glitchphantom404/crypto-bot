from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def favorites_menu(coins):

    buttons = []


    for coin in coins:

        buttons.append(
            [
                InlineKeyboardButton(
                    text=f"❌ Remove {coin}",
                    callback_data=f"remove_{coin}"
                )
            ]
        )


    buttons.append(
        [
            InlineKeyboardButton(
                text="➕ Add Coin",
                callback_data="add_favorite"
            )
        ]
    )


    buttons.append(
        [
            InlineKeyboardButton(
                text="⬅️ Back",
                callback_data="back_menu"
            )
        ]
    )


    return InlineKeyboardMarkup(
        inline_keyboard=buttons
    )