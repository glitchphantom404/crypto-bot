from aiogram.types import InlineKeyboardMarkup
from aiogram.types import InlineKeyboardButton


main_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="📈 Prices",
                callback_data="prices"
            ),

            InlineKeyboardButton(
                text="🔍 Search",
                callback_data="search"
            )
        ],

        [
            InlineKeyboardButton(
                text="🔥 Trending",
                callback_data="trending"
            ),

            InlineKeyboardButton(
                text="⭐ Favorites",
                callback_data="favorites"
            )
        ],

        [
            InlineKeyboardButton(
                text="🌐 Language",
                callback_data="language"
            ),

            InlineKeyboardButton(
                text="⚙️ Settings",
                callback_data="settings"
            )
        ]
    ]
)