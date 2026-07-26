from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message


from bot.keyboards.main_menu import get_main_menu
from bot.services.dashboard import get_dashboard_text


from bot.database import (
    get_language,
    create_user
)



router = Router()



@router.message(Command("start"))
async def start_handler(message: Message):


    user_id = message.from_user.id


    # Create user + default settings

    create_user(
        user_id
    )


    # User language

    language = get_language(
        user_id
    )


    # Dashboard text

    dashboard = get_dashboard_text(
        user_id,
        language
    )


    await message.answer(

        dashboard,

        reply_markup=get_main_menu(
            language
        )

    )