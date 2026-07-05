from aiogram.types import Message
from aiogram import  Router
from aiogram.filters import StateFilter, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

from keyboard import make_inline_keyboard

router=Router()
available_food_names = ["суши", "спагетти", "хачапури"]
available_food_sizes = ["маленькую","среднюю","большую"]
class OrderFood(StatesGroup):
    choosing_name = State()
    choosing_size = State()
@router.message(StateFilter(None),Command("food"))
async def food_handler(message:Message, state:FSMContext):
    await message.answer("выбери блюдо:",
                         reply_markup=make_inline_keyboard(available_food_names,"food"))
    await state.set_state(OrderFood.choosing_name)