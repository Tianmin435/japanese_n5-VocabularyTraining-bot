from vocabulary_reader import (
    get_vocabulary_by_lesson,
    get_vocabulary_count,
    search_vocabulary
)


# Test Lesson 1
words = get_vocabulary_by_lesson(1)

print("Lesson 1 vocabulary count:", len(words))

for word in words[:5]:
    print(
        word["kanji"],
        word["kana"],
        word["romaji"],
        word["meaning"]["en"]
    )


# Test vocabulary count
print("\nLesson 2 count:", get_vocabulary_count(2))


# Test search
print("\nSearch results:")

results = search_vocabulary("teacher")

for word in results[:5]:
    print(word["kana"], "-", word["meaning"]["en"])