from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Lessons")
        ],
        [
            KeyboardButton(text="Grammar")
        ],
        [
            KeyboardButton(text=" About")
        ]
    ],
    resize_keyboard=True
)