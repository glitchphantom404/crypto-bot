from aiogram import Router
from aiogram import F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from bot.states.search_state import SearchState

router = Router()


@router.callback_query(F.data == "prices")
async def prices_button(callback: CallbackQuery):

    await callback.message.answer(
        "📈 Live prices feature coming soon!"
    )

    await callback.answer()


@router.callback_query(F.data == "search")
async def search_button(
    callback: CallbackQuery,
    state: FSMContext
):

    await state.set_state(
        SearchState.waiting_for_coin
    )

    await callback.message.answer(
        "🔍 Send coin name:"
    )

    await callback.answer()


@router.callback_query(F.data == "trending")
async def trending_button(callback: CallbackQuery):

    await callback.message.answer(
        "🔥 Trending coins coming soon!"
    )

    await callback.answer()


@router.callback_query(F.data == "favorites")
async def favorites_button(callback: CallbackQuery):

    await callback.message.answer(
        "⭐ Favorites feature coming soon!"
    )

    await callback.answer()


@router.callback_query(F.data == "language")
async def language_button(callback: CallbackQuery):

    await callback.message.answer(
        "🌐 Language settings coming soon!"
    )

    await callback.answer()


@router.callback_query(F.data == "settings")
async def settings_button(callback: CallbackQuery):

    await callback.message.answer(
        "⚙️ Settings panel coming soon!"
    )

    await callback.answer()