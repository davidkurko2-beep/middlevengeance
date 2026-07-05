from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

courses=[
    {"id":1,"title":"Python"},
    {"id":2,"title":"WEB"},
    {"id":3,"title":"PHP"},
    {"id":4,"title":"C#"},
    {"id":5,"title":"Java"},
    {"id":6,"title":"Ruby"},
]
def make_inline_keyboard(items : list[str], prefix:str):
    builder=InlineKeyboardBuilder()
    for index,item in enumerate(items):
        builder.button(
            text=item,
            callback_data=f"{prefix}:{index}"
        )
    builder.adjust(1)
    return builder.as_markup()
def get_course_dynamic_keyboard():
    builder=InlineKeyboardBuilder()
    for course in courses:
        builder.button(
            text=course["title"],
            callback_data=f"course_{course['id']}"
        )
        builder.adjust(2)
        return builder.as_markup()
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Меню"),
            KeyboardButton(text="О боте"),
        ],
        [
            KeyboardButton(text="Играть"),
            KeyboardButton(text="О игре")
        ]
    ],
    resize_keyboard=True
)
menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Меню"),
            KeyboardButton(text="О боте"),
        ],
        [
            KeyboardButton(text="Играть"),
            KeyboardButton(text="О игре")
        ]
    ],
    resize_keyboard=True
)
game_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="kamen"),
            KeyboardButton(text="noshnici"),
        ],
        [
            KeyboardButton(text="bumaga"),
            KeyboardButton(text="svo")
        ]
    ],
    resize_keyboard=True
)
def get_inline_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="python",callback_data="course_python" )
    builder.button(text="WEB", callback_data="course_web")
    builder.button(text="Android", callback_data="course_python")
    builder.button(text="Gamedev", callback_data="course_gamedev")
    builder.adjust(2)
    return builder.as_markup()