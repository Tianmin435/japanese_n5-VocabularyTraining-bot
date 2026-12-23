from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


lesson_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=f"Lesson {i}",
                callback_data=f"lesson_{i}"
            )
        ]
        for i in range(1, 26)
    ]
)