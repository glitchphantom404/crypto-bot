from aiogram import Router, F
from aiogram.types import CallbackQuery

from bot.services.binance import get_price
from bot.database import get_language
from bot.texts import TEXTS


router = Router()



@router.callback_query(F.data.startswith("ai_"))
async def ai_analysis(
    callback: CallbackQuery
):

    coin = callback.data.replace(
        "ai_",
        ""
    )


    language = get_language(
        callback.from_user.id
    )


    text = TEXTS.get(
        language,
        TEXTS["en"]
    )


    price = get_price(coin)


    if price is None:

        await callback.answer(
            "Coin not found"
        )

        return



    if float(price) > 50000:

        trend = text["bullish"]
        risk = text["medium"]

    else:

        trend = text["neutral"]
        risk = text["high"]



    await callback.message.answer(
        f"""
<b>{text["ai_title"]}</b>


{text["coin"]}:
{coin}


{text["price"]}:
${price}


{text["trend"]}:
{trend}


{text["risk"]}:
{risk}


{text["comment"]}:

{text["ai_comment"]}
""",
        parse_mode="HTML"
    )


    await callback.answer()