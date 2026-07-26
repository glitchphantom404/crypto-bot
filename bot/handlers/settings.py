from aiogram import Router, F
from aiogram.types import CallbackQuery


from bot.keyboards.main_menu import get_main_menu
from bot.keyboards.settings_menu import settings_menu


from bot.database import (
    get_language,
    get_alerts,
    toggle_alerts,
    get_notifications,
    toggle_notifications
)


from bot.texts import TEXTS


router = Router()



# =========================
# OPEN SETTINGS
# =========================


@router.callback_query(
    F.data == "settings"
)
async def settings_button(
    callback: CallbackQuery
):


    user_id = callback.from_user.id


    language = get_language(
        user_id
    )


    alerts = get_alerts(
        user_id
    )


    notifications = get_notifications(
        user_id
    )



    await callback.message.edit_text(

        TEXTS[language].get(
            "settings",
            "⚙️ Settings"
        ),

        reply_markup=settings_menu(
            alerts,
            notifications,
            language
        )
    )


    await callback.answer()





# =========================
# TOGGLE ALERTS
# =========================


@router.callback_query(
    F.data == "toggle_alerts"
)
async def toggle_alerts_button(
    callback: CallbackQuery
):


    user_id = callback.from_user.id


    toggle_alerts(
        user_id
    )


    await update_settings(
        callback
    )


    await callback.answer()





# =========================
# TOGGLE NOTIFICATIONS
# =========================


@router.callback_query(
    F.data == "toggle_notifications"
)
async def toggle_notifications_button(
    callback: CallbackQuery
):


    user_id = callback.from_user.id


    toggle_notifications(
        user_id
    )


    await update_settings(
        callback
    )


    await callback.answer()





# =========================
# UPDATE SETTINGS PAGE
# =========================


async def update_settings(
    callback: CallbackQuery
):


    user_id = callback.from_user.id


    language = get_language(
        user_id
    )


    alerts = get_alerts(
        user_id
    )


    notifications = get_notifications(
        user_id
    )



    await callback.message.edit_reply_markup(

        reply_markup=settings_menu(

            alerts,

            notifications,

            language

        )
    )





# =========================
# BACK TO MENU
# =========================


@router.callback_query(
    F.data == "back_menu"
)
async def back_menu_button(
    callback: CallbackQuery
):


    user_id = callback.from_user.id


    language = get_language(
        user_id
    )


    await callback.message.edit_text(

        "🚀 Crypto Alert Dashboard",

        reply_markup=get_main_menu(
            language
        )
    )


    await callback.answer()