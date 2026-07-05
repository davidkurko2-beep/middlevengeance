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

from keyboard import main_keyboard, menu_keyboard, get_inline_keyboard, get_course_dynamic_keyboard, courses

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()
@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Oi, {html.bold(message.from_user.full_name)}, you're officially in the book\n"
                         f"выбери действие", reply_markup=main_keyboard)

@dp.message(Command("help!"))
async def command_help_handler(message : Message):
    await message.answer(f"blud you are NOT getting out of book 😂😭🙏 \n"
                         f"options: \n"
                         f"start \n"
                         f"help! \n"
                         f"about \n"
                         )

@dp.message(Command("about"))
async def command_about_handler(message : Message):
    await message.answer("fairs 😥😔")

@dp.message(Command("contacts"))
async def command_contacts_handler(message : Message):
    await message.answer("unfairs 😥😔")

@dp.message(F.text().in_({"отказано","otkazano"}))
async  def message_otkazano(message: Message):
    await message.answer("ti v knige")

@dp.message(F.text() == "я не в книге")
async  def message_pro_knigu(message: Message):
    photo = FSInputFile("media/Снимок экрана 2026-05-10 171928.png")
    await message.answer_photo(photo =photo)
@dp.message(F.text=="Меню")
async def message_hello(message : Message):
    await message.answer("vi v menu \n"
                         "kursi", reply_markup=get_course_dynamic_keyboard())

@dp.message(F.text() == "как убрать себя из книги")
async  def message_remove_yourself(message: Message):
    await message.answer_photo(photo="https://avatars.mds.yandex.net/i?id=bd7c4c5f0ae8e76063352e4d373ba3eb_l-10521504-images-thumbs&n=13",)
@dp.message(F.text() == "menu")
async  def message_otkazano(message: Message):
    await message.answer("ti v knige", reply_markup=menu_keyboard)
@dp.message(F.text() == "game")
async  def message_otkazano(message: Message):
    await message.answer("vigrai i smosheh ubrat sebya iz knigi", reply_markup=menu_keyboard)
@dp.callback_query(F.data=="Курсы")
async def course_callback(callback : CallbackQuery):
    course_id=int(callback.data.split("_")[1])
    print(course_id)
    selected_course=None
    for course in courses:
        if course["id"]==course_id:
            selected_course=course
            break
    if selected_course is None:
        await callback.message.answer("Курс не найден")
        await callback.answer()
    await callback.message.answer(f"Ты выбрал курс: {selected_course['title']}")
    await callback.answer()
@dp.message()
async def echo_handler(message: Message) -> None:
    """
    Handler will forward receive a message back to the sender

    By default, message handler will handle all message types (like a text, photo, sticker etc.)
    """
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("🐶🐶🐶🐶")
async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())