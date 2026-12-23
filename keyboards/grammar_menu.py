from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


grammar_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=f"Lesson {lesson_number}",
                callback_data=f"grammar_lesson_{lesson_number}",
            )
        ]
        for lesson_number in range(1, 26)
    ]
)
