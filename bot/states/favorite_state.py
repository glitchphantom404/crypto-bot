from aiogram.fsm.state import StatesGroup, State


class FavoriteState(StatesGroup):

    waiting_for_coin = State()
