import asyncio
import logging
import sys
import os
from os import getenv

from aiogram import Bot, Dispatcher, html, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, CallbackQuery
from dotenv import  load_dotenv
from handlers.ordering_food import router as food_router
from keyboard import main_keyboard, menu_keyboard, get_inline_keyboard, get_course_dynamic_keyboard, courses

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()
@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Oi, {html.bold(message.from_user.full_name)}, you're officially in the book\n"
                         f"выбери действие", reply_markup=main_keyboard)
#
#
# @dp.callback_query(F.data.startswith("course_"))
# async def course_callback(callback : CallbackQuery):
#     course_id=int(callback.data.split("_")[1])
#     print(course_id)
#     selected_course=None
#     for course in courses:
#         if course["id"]==course_id:
#             selected_course=course
#             break
#     if selected_course is None:
#         await callback.message.answer("Курс не найден")
#         await callback.answer()
#     await callback.message.answer(f"Ты выбрал курс: {selected_course['title']}")
#     await callback.answer()
# @dp.message()
# async def echo_handler(message: Message) -> None:
#     """
#     Handler will forward receive a message back to the sender
#
#     By default, message handler will handle all message types (like a text, photo, sticker etc.)
#     """
#     try:
#         await message.send_copy(chat_id=message.chat.id)
#     except TypeError:
#         await message.answer("🐶🐶🐶🐶")
async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp.include_router(food_router)
    await dp.start_polling(bot)
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())