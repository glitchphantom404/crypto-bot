import asyncio


from aiogram import Bot, Dispatcher


from bot.config import BOT_TOKEN

from bot.database import init_db

from bot.handlers.alerts import router as alerts_router
from bot.services.alert_checker import start_alert_checker
from bot.handlers.start import router as start_router
from bot.handlers.price import router as price_router
from bot.handlers.menu import router as menu_router
from bot.handlers.search import router as search_router
from bot.handlers.favorites import router as favorites_router
from bot.handlers import settings


async def main():

    init_db()


    bot = Bot(
        token=BOT_TOKEN
    )


    dp = Dispatcher()



    dp.include_router(start_router)
    dp.include_router(price_router)
    dp.include_router(menu_router)
    dp.include_router(search_router)
    dp.include_router(favorites_router)
    dp.include_router(settings.router)
    dp.include_router(alerts_router)

    print("Bot started...")

    asyncio.create_task(
        start_alert_checker(bot)
    )

    await dp.start_polling(bot)




if __name__ == "__main__":

    asyncio.run(main())