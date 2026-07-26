from aiogram.types import InlineKeyboardMarkup
from aiogram.types import InlineKeyboardButton


language_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🇦🇲 Հայերեն",
                callback_data="lang_hy"
            )
        ],
        [
            InlineKeyboardButton(
                text="🇺🇸 English",
                callback_data="lang_en"
            )
        ],
        [
            InlineKeyboardButton(
                text="🇷🇺 Русский",
                callback_data="lang_ru"
            )
        ]
    ]
)