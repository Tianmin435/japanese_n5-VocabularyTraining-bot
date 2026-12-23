from services.vocabulary_service import (
    get_lesson_vocabulary,
    get_lesson_vocabulary_count,
    find_vocabulary,
    format_vocabulary
)


# Test 1: Retrieve Lesson 1
words = get_lesson_vocabulary(1)

print("Lesson 1:", len(words))


# Test 2: Count vocabulary
count = get_lesson_vocabulary_count(1)

print("Vocabulary count:", count)


# Test 3: Search
results = find_vocabulary("teacher")

print("\nSearch results:")

for word in results[:3]:
    print("--------------------")
    print(format_vocabulary(word))


# Test 4: Format one word
print("\nSingle vocabulary entry:")

if words:
    print(format_vocabulary(words[0]))