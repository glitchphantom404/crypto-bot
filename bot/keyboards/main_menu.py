from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton



def get_main_menu(language):


    texts = {


        "en": {

            "dashboard": "🚀 Dashboard",

            "prices": "📈 Prices",

            "search": "🔍 Search",

            "trending": "🔥 Trending",

            "favorites": "⭐ Favorites",

            "alerts": "🔔 Alerts",

            "profile": "👤 Profile",

            "settings": "⚙️ Settings"

        },



        "hy": {

            "dashboard": "🚀 Dashboard",

            "prices": "📈 Գներ",

            "search": "🔍 Որոնում",

            "trending": "🔥 Թրենդային",

            "favorites": "⭐ Ընտրյալներ",

            "alerts": "🔔 Alert-ներ",

            "profile": "👤 Պրոֆիլ",

            "settings": "⚙️ Կարգավորումներ"

        },



        "ru": {

            "dashboard": "🚀 Dashboard",

            "prices": "📈 Цены",

            "search": "🔍 Поиск",

            "trending": "🔥 Тренды",

            "favorites": "⭐ Избранное",

            "alerts": "🔔 Алерты",

            "profile": "👤 Профиль",

            "settings": "⚙️ Настройки"

        }

    }



    t = texts.get(
        language,
        texts["en"]
    )



    return InlineKeyboardMarkup(

        inline_keyboard=[


            [

                InlineKeyboardButton(
                    text=t["dashboard"],
                    callback_data="dashboard"
                )

            ],



            [

                InlineKeyboardButton(
                    text=t["prices"],
                    callback_data="prices"
                ),

                InlineKeyboardButton(
                    text=t["search"],
                    callback_data="search"
                )

            ],



            [

                InlineKeyboardButton(
                    text=t["trending"],
                    callback_data="trending"
                ),

                InlineKeyboardButton(
                    text=t["favorites"],
                    callback_data="favorites"
                )

            ],



            [

                InlineKeyboardButton(
                    text=t["alerts"],
                    callback_data="alerts"
                ),

                InlineKeyboardButton(
                    text=t["profile"],
                    callback_data="profile"
                )

            ],



            [

                InlineKeyboardButton(
                    text=t["settings"],
                    callback_data="settings"
                )

            ]

        ]

    )