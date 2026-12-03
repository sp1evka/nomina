import unittest
from count_words import count_words

class TestCountWords(unittest.TestCase):
    def test_two_words(self):
        self.assertEqual(count_words("Hello world"), 2)

    def test_multiple_spaces_and_edges(self):
        self.assertEqual(count_words("  Hello   world  "), 2)

    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)

    def test_only_spaces(self):
        self.assertEqual(count_words("     "), 0)

    def test_one_word(self):
        self.assertEqual(count_words("Python"), 1)

    def test_tabs_and_newlines(self):
        self.assertEqual(count_words("Hello\tworld\nTest"), 3)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            count_words(None)

if __name__ == "__main__":
    unittest.main()