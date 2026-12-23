
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from keyboards.main_menu import main_menu
from keyboards.lesson_menu import lesson_menu
from keyboards.grammar_menu import grammar_menu
from database.grammar.grammar_reader import (
    get_grammar_by_lesson,
    get_related_grammar_by_lesson,
)
from services.vocabulary_service import (
    format_vocabulary,
    get_lesson_vocabulary,
)
from services.dataset_search import search_dataset

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):

    welcome_text = (
        "Welcome to Japanese N5 Sensei!\n\n"
        "日本語を勉強しましょう！\n"
        "Let's study Japanese!\n\n"
        "Learn Japanese with Minna no Nihongo.\n"
        "Practise through structured exercises."
    )

    await message.answer(
        welcome_text,
        reply_markup=main_menu
    )


@router.message(F.text == "Lessons")
async def lessons_handler(message: Message):

    await message.answer(
        "Minna no Nihongo Shokyu I\n\n"
        "Select a lesson:",
        reply_markup=lesson_menu
    )


@router.message(F.text == "Vocabulary")
async def vocabulary_handler(message: Message):
    await message.answer("Vocabulary section is coming.")


@router.message(F.text == "Grammar")
async def grammar_handler(message: Message):
    await message.answer(
        "N5 Grammar\n\nSelect a lesson:",
        reply_markup=grammar_menu,
    )


@router.message(F.text == "Exercises")
async def exercises_handler(message: Message):
    await message.answer("Exercises section is coming.")


@router.message(F.text == "About")
async def about_handler(message: Message):
    await message.answer(
        "Japanese N5 Sensei\n\n"
        "A Japanese learning bot based on "
        "Minna no Nihongo Shokyu I."
    )


@router.message(F.text)
async def dataset_question_handler(message: Message):
    await message.answer(search_dataset(message.text or ""))


@router.callback_query(F.data.startswith("lesson_"))
async def lesson_callback(callback: CallbackQuery):
    lesson_number = int(callback.data.split("_")[1])
    words = get_lesson_vocabulary(lesson_number)

    await callback.answer()

    if not words:
        await callback.message.answer(
            f"No vocabulary is available for Lesson {lesson_number} yet."
        )
        return

    messages = []
    current_message = (
        f"Minna no Nihongo - Lesson {lesson_number}\n"
        f"Vocabulary ({len(words)} words)\n\n"
    )

    for word in words:
        entry = format_vocabulary(word)
        if len(current_message) + len(entry) + 2 > 3500:
            messages.append(current_message.rstrip())
            current_message = (
                f"Lesson {lesson_number} Vocabulary (continued)\n\n"
            )
        current_message += f"{entry}\n\n"

    messages.append(current_message.rstrip())
    for message_text in messages:
        await callback.message.answer(message_text)


@router.callback_query(F.data.startswith("grammar_lesson_"))
async def grammar_lesson_callback(callback: CallbackQuery):
    lesson_number = int(callback.data.rsplit("_", 1)[1])
    grammar_points = get_grammar_by_lesson(lesson_number)
    is_review = not grammar_points
    if is_review:
        grammar_points = get_related_grammar_by_lesson(lesson_number)

    await callback.answer()

    if not grammar_points:
        await callback.message.answer(
            f"No grammar points are available for Lesson {lesson_number}."
        )
        return

    messages = []
    if is_review:
        current_message = (
            f"N5 Grammar - Lesson {lesson_number} Related Review "
            f"({len(grammar_points)} points)\n"
            "The dataset has no direct lesson-specific entries here; "
            "these are related review points, not official lesson matches.\n\n"
        )
    else:
        current_message = (
            f"N5 Grammar - Lesson {lesson_number} "
            f"({len(grammar_points)} points)\n"
            "Lesson grouping is a best-effort estimate; please review it.\n\n"
        )

    for point in grammar_points:
        examples = "\n".join(
            f"• {example['ja']} — {example['en']}"
            for example in point.get("examples", [])
        )
        entry = (
            f"{point['pattern']}\n"
            f"Meaning: {point['meaning']}\n"
            f"Formation: {point.get('formation', 'Not provided')}\n"
            f"{examples}\n"
        )
        if point.get("notes"):
            entry += f"Note: {point['notes']}\n"

        if len(current_message) + len(entry) + 2 > 3500:
            messages.append(current_message.rstrip())
            current_message = (
                f"Lesson {lesson_number} Grammar (continued)\n\n"
            )
        current_message += f"{entry}\n"

    messages.append(current_message.rstrip())
    for message_text in messages:
        await callback.message.answer(message_text)