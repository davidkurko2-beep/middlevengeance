from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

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