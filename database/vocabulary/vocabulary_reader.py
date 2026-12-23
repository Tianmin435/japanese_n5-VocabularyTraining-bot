import yaml
from pathlib import Path


BASE_DIR = Path(__file__).parent.parent
SOURCE_FILE = BASE_DIR / "sources" / "minna-no-ds.yaml"


def load_dataset():
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(
            f"Vocabulary dataset not found: {SOURCE_FILE}"
        )

    with open(SOURCE_FILE, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def get_vocabulary_by_lesson(lesson_number: int):
    data = load_dataset()

    lesson_key = f"lesson-{lesson_number:02d}"

    if lesson_key not in data:
        return []

    vocabulary = data[lesson_key]

    return [
        word for word in vocabulary
        if 2 in word["edition"]
    ]


def get_vocabulary_count(lesson_number: int):
    return len(get_vocabulary_by_lesson(lesson_number))


def search_vocabulary(keyword: str):
    data = load_dataset()
    keyword = keyword.lower().strip()

    results = []

    for lesson_number in range(1, 26):
        lesson_key = f"lesson-{lesson_number:02d}"

        if lesson_key not in data:
            continue

        for word in data[lesson_key]:

            if 2 not in word["edition"]:
                continue

            searchable_fields = [
                word.get("kanji") or "",
                word.get("kana") or "",
                word.get("romaji") or "",
                word.get("meaning", {}).get("en", "")
            ]

            if any(
                keyword in str(value).lower()
                for value in searchable_fields
            ):
                results.append(word)

    return results