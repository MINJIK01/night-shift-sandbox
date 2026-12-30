import unittest

from textstats.vowels import count_vowels


class CountVowelsTest(unittest.TestCase):
    def test_lowercase(self):
        self.assertEqual(count_vowels("hello"), 2)

    def test_uppercase(self):
        self.assertEqual(count_vowels("AEIOU"), 5)

    def test_empty(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("rhythm"), 0)


if __name__ == "__main__":
    unittest.main()
