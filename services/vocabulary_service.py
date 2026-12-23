from database.vocabulary.vocabulary_reader import (
    get_vocabulary_by_lesson,
    search_vocabulary,
    get_vocabulary_count
)


def get_lesson_vocabulary(lesson_number: int):
    return get_vocabulary_by_lesson(lesson_number)


def get_lesson_vocabulary_count(lesson_number: int):
    return get_vocabulary_count(lesson_number)


def find_vocabulary(keyword: str):
    if not keyword or not keyword.strip():
        return []

    return search_vocabulary(keyword)


def format_vocabulary(word: dict):
    kanji = word.get("kanji") or word["kana"]
    kana = word.get("kana") or ""
    romaji = word.get("romaji") or ""
    meaning = word.get("meaning", {}).get("en", "")

    return (
        f"{kanji}\n"
        f"Reading: {kana}\n"
        f"Romaji: {romaji}\n"
        f"Meaning: {meaning}"
    )