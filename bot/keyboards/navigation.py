from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def back_button():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⬅️ Back",
                    callback_data="back_menu"
                )
            ]
        ]
    )