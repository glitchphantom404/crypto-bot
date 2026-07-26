from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext


from bot.states.search_state import SearchState


from bot.keyboards.navigation import back_button
from bot.keyboards.main_menu import get_main_menu
from bot.keyboards.language_menu import language_menu


from bot.database import (
    get_language,
    set_language,
    get_user_profile,
    get_alerts
)


from bot.services.trending import get_trending_coins
from bot.services.dashboard import get_dashboard_text


from bot.texts import TEXTS



router = Router()


print("MENU LOADED")



# ==================================
# DASHBOARD
# ==================================

@router.callback_query(F.data == "dashboard")
async def dashboard_button(callback: CallbackQuery):

    user_id = callback.from_user.id

    language = get_language(user_id)


    text = get_dashboard_text(
        user_id,
        language
    )


    await callback.message.edit_text(
        text,
        reply_markup=get_main_menu(language)
    )


    await callback.answer()



# ==================================
# PRICES
# ==================================

@router.callback_query(F.data == "prices")
async def prices_button(callback: CallbackQuery):

    language = get_language(
        callback.from_user.id
    )


    await callback.message.edit_text(
        TEXTS[language]["prices"],
        reply_markup=back_button()
    )


    await callback.answer()



# ==================================
# SEARCH
# ==================================

@router.callback_query(F.data == "search")
async def search_button(
    callback: CallbackQuery,
    state: FSMContext
):

    language = get_language(
        callback.from_user.id
    )


    await state.set_state(
        SearchState.waiting_for_coin
    )


    await callback.message.edit_text(
        TEXTS[language]["search"],
        reply_markup=back_button()
    )


    await callback.answer()



# ==================================
# TRENDING
# ==================================

@router.callback_query(F.data == "trending")
async def trending_button(callback: CallbackQuery):

    language = get_language(
        callback.from_user.id
    )


    coins = get_trending_coins()



    if not coins:

        await callback.message.edit_text(
            TEXTS[language]["unable_trending"],
            reply_markup=back_button()
        )

        await callback.answer()
        return



    text = (
        f"<b>{TEXTS[language]['trending_title']}</b>\n\n"
    )


    for i, coin in enumerate(
        coins,
        start=1
    ):


        change = coin["change"]


        emoji = (
            "📈"
            if change >= 0
            else
            "📉"
        )


        text += (

            f"{i}. <b>{coin['name']}</b> "
            f"({coin['symbol']})\n"

            f"💰 ${coin['price']}\n"

            f"{emoji} {change}%\n\n"

        )



    await callback.message.edit_text(
        text,
        reply_markup=back_button(),
        parse_mode="HTML"
    )


    await callback.answer()



# ==================================
# LANGUAGE MENU
# ==================================

@router.callback_query(F.data == "language")
async def language_handler(callback: CallbackQuery):

    language = get_language(
        callback.from_user.id
    )


    await callback.message.edit_text(

        TEXTS[language]["language"],

        reply_markup=language_menu

    )


    await callback.answer()



# ==================================
# CHANGE LANGUAGE
# ==================================

@router.callback_query(F.data.startswith("lang_"))
async def change_language(callback: CallbackQuery):

    language = callback.data.split("_")[1]


    set_language(
        callback.from_user.id,
        language
    )


    dashboard = get_dashboard_text(
        callback.from_user.id,
        language
    )


    await callback.message.edit_text(

        dashboard,

        reply_markup=get_main_menu(language)

    )


    await callback.answer()



# ==================================
# PROFILE
# ==================================

@router.callback_query(F.data == "profile")
async def profile_button(callback: CallbackQuery):

    user_id = callback.from_user.id


    language = get_language(
        user_id
    )


    profile = get_user_profile(
        user_id
    )


    notifications = (
        "🟢 ON"
        if profile["notifications"]
        else
        "🔴 OFF"
    )



    if language == "hy":

        text = (

            "👤 Պրոֆիլ\n\n"

            f"🆔 ID: {profile['user_id']}\n"

            f"🌐 Լեզու: {language}\n"

            f"⭐ Ընտրյալներ: {profile['favorites']}\n"

            f"🔔 Alert-ներ: {profile['alerts']}\n"

            f"🔕 Notifications: {notifications}"

        )


    elif language == "ru":

        text = (

            "👤 Профиль\n\n"

            f"🆔 ID: {profile['user_id']}\n"

            f"🌐 Язык: {language}\n"

            f"⭐ Избранное: {profile['favorites']}\n"

            f"🔔 Алерты: {profile['alerts']}\n"

            f"🔕 Уведомления: {notifications}"

        )


    else:

        text = (

            "👤 Profile\n\n"

            f"🆔 ID: {profile['user_id']}\n"

            f"🌐 Language: {language}\n"

            f"⭐ Favorites: {profile['favorites']}\n"

            f"🔔 Alerts: {profile['alerts']}\n"

            f"🔕 Notifications: {notifications}"

        )



    await callback.message.edit_text(

        text,

        reply_markup=back_button()

    )


    await callback.answer()

# ==================================
# ALERTS
# ==================================

@router.callback_query(F.data == "alerts")
async def alerts_button(callback: CallbackQuery):


    user_id = callback.from_user.id


    language = get_language(
        user_id
    )


    status = get_alerts(
        user_id
    )


    state = "🟢 ON" if status else "🔴 OFF"



    if language == "hy":

        text = (
            "🔔 Alert կարգավորումներ\n\n"
            f"Վիճակ: {state}"
        )


    elif language == "ru":

        text = (
            "🔔 Настройки алертов\n\n"
            f"Статус: {state}"
        )


    else:

        text = (
            "🔔 Alert Settings\n\n"
            f"Status: {state}"
        )



    await callback.message.edit_text(

        text,

        reply_markup=back_button()

    )


    await callback.answer()



# ==================================
# BACK
# ==================================

@router.callback_query(F.data == "back_menu")
async def back_menu_button(callback: CallbackQuery):

    user_id = callback.from_user.id


    language = get_language(
        user_id
    )


    dashboard = get_dashboard_text(
        user_id,
        language
    )


    await callback.message.edit_text(

        dashboard,

        reply_markup=get_main_menu(language)

    )


    await callback.answer()