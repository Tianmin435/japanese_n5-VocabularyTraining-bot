
import json
from pathlib import Path


BASE_DIR = Path(__file__).parent
LESSONS_DIR = BASE_DIR / "lessons"


def get_lesson(lesson_number: int):

    file_path = LESSONS_DIR / f"lesson_{lesson_number:02d}.json"

    if not file_path.exists():
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        lesson_data = json.load(file)

    return lesson_data
