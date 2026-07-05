from aiogram.types import Message, CallbackQuery
from aiogram import Router, F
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
@router.callback_query(StateFilter(OrderFood.choosing_name),F.data.startswith("food"))
async def food_callback_handler(callback:CallbackQuery,state:FSMContext):
    food_index=int(callback.data.split(":")[1])
    food_name=available_food_names[food_index]
    await state.update_data(food_name=food_name)
    await callback.message.edit_text(
        f"вы выбрали: {food_name}\n\n"
        "Теперь выбери размер порции:",
        reply_markup=make_inline_keyboard(available_food_sizes,"size")
    )
    await state.set_state(OrderFood.choosing_size)
    await callback.answer()
@router.callback_query(StateFilter(OrderFood.choosing_name),F.data.startswith("size"))
async def food_callback_handler(callback:CallbackQuery,state:FSMContext):
    size_index=int(callback.data.split(":")[1])
    size_name=available_food_names[size_index]
    user_data = await state.get_data()
    food_name=user_data["food_name"]
    await callback.message.edit_text(
        f"заказ принят \n\n"
        f"блюдо: {food_name}\n"
        f"размер: {size_name}"
    )
    await state.clear()
    await callback.answer()
#d