import sqlite3
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from bot.keyboards.main_menu import main_menu

router = Router()


@router.message(Command("start"))
async def start_handler(message: Message):

    conn = sqlite3.connect("crypto_bot.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO users (user_id) VALUES (?)",
        (message.from_user.id,)
    )

    conn.commit()

    await message.answer(
        "🚀 Welcome to Crypto Alert Bot",
        reply_markup=main_menu
    )