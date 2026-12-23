import unittest

from services.dataset_search import search_dataset


class DatasetSearchTests(unittest.TestCase):
    def test_searches_vocabulary_from_a_question(self):
        result = search_dataset("What is teacher in Japanese?")

        self.assertIn("Vocabulary:", result)
        self.assertIn("先生", result)
        self.assertIn("Meaning: teacher", result)

    def test_searches_grammar_by_romaji(self):
        result = search_dataset("wa")

        self.assertIn("Grammar:", result)
        self.assertIn("〜は", result)

    def test_suggests_shorter_keywords_when_no_match_exists(self):
        result = search_dataset("quantum astrophysics")

        self.assertIn("couldn't find", result)
        self.assertIn("shorter keyword", result)


if __name__ == "__main__":
    unittest.main()
