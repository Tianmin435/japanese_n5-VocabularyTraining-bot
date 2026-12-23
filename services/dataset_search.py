import re

from database.grammar.grammar_reader import load_grammar
from database.vocabulary.vocabulary_reader import load_dataset
from services.vocabulary_service import format_vocabulary


STOP_WORDS = {
    "a", "about", "and", "are", "can", "do", "does", "explain", "for",
    "give", "grammar", "how", "i", "in", "is", "it", "japanese", "me",
    "mean", "meaning", "means", "of", "please", "show", "tell", "that",
    "the", "this", "to", "vocabulary", "what", "when", "where", "which",
    "who", "with", "word", "words", "you",
}


def _normalize(value: str) -> str:
    return "".join(re.findall(r"[\w]", value.lower()))


def _query_terms(query: str):
    return [
        term
        for term in re.findall(r"[a-z0-9]+", query.lower())
        if len(term) > 1 and term not in STOP_WORDS
    ]


def _score_fields(query, terms, fields, japanese_fields=()):
    score = 0
    for field in fields:
        normalized_field = _normalize(str(field or ""))
        if not normalized_field:
            continue
        for term in terms:
            if normalized_field == term:
                score += 5
            elif term in normalized_field:
                score += 2

    japanese_query = "".join(
        re.findall(r"[\u3040-\u30ff\u3400-\u9fff]", query)
    )
    for field in japanese_fields:
        normalized_field = _normalize(str(field or ""))
        if (
            normalized_field
            and normalized_field in japanese_query
            and (len(normalized_field) > 1 or len(japanese_query) <= 2)
        ):
            score += 4

    return score


def search_dataset(query: str, limit: int = 3) -> str:
    query = query.strip()
    terms = _query_terms(query)
    if not query:
        return "Send a Japanese or English keyword to search the dataset."

    vocabulary_matches = []
    dataset = load_dataset()
    for lesson_number in range(1, 26):
        lesson = dataset.get(f"lesson-{lesson_number:02d}", [])
        for word in lesson:
            if 2 not in word.get("edition", []):
                continue
            kanji = word.get("kanji") or ""
            kana = word.get("kana") or ""
            romaji = word.get("romaji") or ""
            meaning = word.get("meaning", {}).get("en", "")
            score = _score_fields(
                query,
                terms,
                (kanji, kana, romaji, meaning),
                (kanji, kana),
            )
            if score:
                vocabulary_matches.append((score, lesson_number, word))

    grammar_matches = []
    for point in load_grammar():
        examples = point.get("examples", [])
        fields = [
            point.get("id", ""),
            point.get("pattern", ""),
            point.get("romaji", ""),
            point.get("meaning", ""),
            point.get("formation", ""),
            point.get("notes", ""),
            *point.get("tags", []),
            *(
                value
                for example in examples
                for value in (example.get("ja", ""), example.get("en", ""))
            ),
        ]
        score = _score_fields(
            query,
            terms,
            fields,
            (point.get("pattern", ""), *(example.get("ja", "") for example in examples)),
        )
        if score:
            grammar_matches.append((score, point))

    vocabulary_matches.sort(key=lambda result: result[0], reverse=True)
    grammar_matches.sort(key=lambda result: result[0], reverse=True)

    if not vocabulary_matches and not grammar_matches:
        return (
            "I couldn't find that in the Japanese N5 dataset. "
            "Try a shorter keyword, such as 'teacher', 'wa', or '先生'."
        )

    sections = ["Matches from your Japanese N5 dataset:"]
    if vocabulary_matches:
        sections.append("\nVocabulary:")
        for _, lesson_number, word in vocabulary_matches[:limit]:
            sections.append(
                f"Lesson {lesson_number}\n{format_vocabulary(word)}"
            )

    if grammar_matches:
        sections.append("\nGrammar:")
        for _, point in grammar_matches[:limit]:
            sections.append(
                f"{point['pattern']}\n"
                f"Meaning: {point['meaning']}\n"
                f"Formation: {point.get('formation', 'Not provided')}"
            )
            example = next(iter(point.get("examples", [])), None)
            if example:
                sections.append(
                    f"Example: {example.get('ja', '')} "
                    f"({example.get('en', '')})"
                )

    response = "\n\n".join(sections)
    if len(response) > 3500:
        response = response[:3497].rstrip() + "..."
    return response
