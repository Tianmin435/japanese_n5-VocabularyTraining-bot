
import yaml
from pathlib import Path

# Locate the YAML dataset
SOURCE_FILE = Path(__file__).parent / "sources" / "minna-no-ds.yaml"

# Check whether the file exists
if not SOURCE_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {SOURCE_FILE}"
    )

# Load the YAML dataset
with open(SOURCE_FILE, "r", encoding="utf-8") as file:
    data = yaml.safe_load(file)

print("Dataset loaded successfully!")

# Display dataset information
print("\nLanguages:")
print(data["languages"])

print("\nTotal lessons:")
print(len(data["lessons"]))

# Inspect Lesson 1
lesson = data["lesson-01"]

print("\nLesson 1 vocabulary count:")
print(len(lesson))

# Count Second Edition entries
second_edition_words = [
    word for word in lesson
    if 2 in word["edition"]
]

print("\nSecond Edition vocabulary count:")
print(len(second_edition_words))

# Inspect the structure of one entry
print("\nVocabulary entry fields:")
print(list(lesson[0].keys()))

print("\nInspection completed!")


print("\n========== LESSON SUMMARY ==========")

total_words = 0

for lesson_number in range(1, 26):
    lesson_key = f"lesson-{lesson_number:02d}"
    words = data[lesson_key]

    second_edition_words = [
        word for word in words
        if 2 in word["edition"]
    ]

    count = len(second_edition_words)
    total_words += count

    print(
        f"Lesson {lesson_number:02d}: "
        f"{count} Second Edition words"
    )

print("------------------------------------")
print(f"Total: {total_words} words")
