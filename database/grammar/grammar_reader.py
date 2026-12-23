import json
from pathlib import Path


SOURCE_FILE = Path(__file__).parent / "n5.json"

LESSON_BY_ID = {
    "wa": 1,
    "mo": 1,
    "no": 1,
    "ka-question": 1,
    "desu": 1,
    "de-wa-arimasen-ja-nai": 1,
    "ka-or": 2,
    "o-kudasai": 2,
    "kore-sore-are-dore": 2,
    "kono-sono-ano-dono": 2,
    "koko-soko-asoko-doko": 3,
    "ni-time": 4,
    "kara-from": 4,
    "made": 4,
    "ne": 4,
    "deshita": 4,
    "masu": 4,
    "masen": 4,
    "mashita": 4,
    "masen-deshita": 4,
    "goro": 4,
    "ni-destination": 5,
    "e": 5,
    "de-means": 5,
    "to-and": 5,
    "to-with": 5,
    "o": 6,
    "de-place": 6,
    "mashou": 6,
    "masen-ka": 6,
    "ni-indirect-object": 7,
    "mou-ta": 7,
    "yo": 8,
    "ga-but": 8,
    "na-na-adjective": 8,
    "ga-subject": 9,
    "ga-suki-ga-kirai": 9,
    "ga-jouzu-ga-heta": 9,
    "kara-reason": 9,
    "amari-nai": 9,
    "zenzen-nai": 9,
    "ni-location": 10,
    "ya": 10,
    "ga-aru-ga-iru": 10,
    "nani-mo-nai-dare-mo-nai": 10,
    "nani-ka-dare-ka-doko-ka": 10,
    "ni-frequency": 11,
    "dake": 11,
    "kurai-gurai": 11,
    "yori": 12,
    "no-hou-ga-yori": 12,
    "to-to-dochira-ga": 12,
    "no-naka-de-ga-ichiban": 12,
    "ku-nai-katta-ku-nakatta": 12,
    "tai": 13,
    "ga-hoshii": 13,
    "ni-iku": 13,
    "ni-suru": 13,
    "te-kudasai": 14,
    "te-iru": 14,
    "mashou-ka": 14,
    "te-mo-ii": 15,
    "te-wa-ikenai": 15,
    "mada-te-inai": 15,
    "te": 16,
    "te-kara": 16,
    "ato-de": 16,
    "nagara": 16,
    "kute-de": 16,
    "nai": 17,
    "naide-kudasai": 17,
    "nakereba-naranai-nakute-wa-ikenai": 17,
    "nakute-mo-ii": 17,
    "mae-ni": 18,
    "ta": 19,
    "tari-tari-suru": 19,
    "ta-koto-ga-aru": 19,
    "ku-naru-ni-naru": 19,
    "da": 20,
    "deshou": 21,
    "to-iu-named": 22,
}

RELATED_REVIEW_BY_LESSON = {
    23: ("mae-ni", "ato-de", "te-kara", "goro"),
    24: ("o-kudasai", "te-kudasai", "te-mo-ii"),
    25: ("kara-reason", "ga-but", "deshou"),
}


def load_grammar():
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(f"Grammar dataset not found: {SOURCE_FILE}")

    with SOURCE_FILE.open(encoding="utf-8") as file:
        grammar = json.load(file)

    if not isinstance(grammar, list):
        raise ValueError("Grammar dataset must contain a JSON list.")

    dataset_ids = [item.get("id") for item in grammar]
    if len(dataset_ids) != len(set(dataset_ids)):
        raise ValueError("Grammar dataset contains duplicate or missing IDs.")

    unknown_ids = set(dataset_ids) - LESSON_BY_ID.keys()
    if unknown_ids:
        raise ValueError(
            "Grammar dataset entries have no lesson mapping: "
            + ", ".join(sorted(unknown_ids))
        )

    return grammar


def get_grammar_by_lesson(lesson_number: int):
    if not 1 <= lesson_number <= 25:
        raise ValueError("Lesson number must be between 1 and 25.")

    return [
        item
        for item in load_grammar()
        if LESSON_BY_ID[item["id"]] == lesson_number
    ]


def get_related_grammar_by_lesson(lesson_number: int):
    if not 1 <= lesson_number <= 25:
        raise ValueError("Lesson number must be between 1 and 25.")

    related_ids = RELATED_REVIEW_BY_LESSON.get(lesson_number, ())
    return [
        item
        for item in load_grammar()
        if item["id"] in related_ids
    ]
