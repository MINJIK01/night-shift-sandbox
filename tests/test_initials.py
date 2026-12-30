import unittest

from textstats.initials import initials


class InitialsTest(unittest.TestCase):
    def test_two_words(self):
        self.assertEqual(initials("john smith"), "JS")

    def test_empty(self):
        self.assertEqual(initials(""), "")

    def test_extra_whitespace(self):
        self.assertEqual(initials("  ada   lovelace "), "AL")

    def test_single_word(self):
        self.assertEqual(initials("alice"), "A")


if __name__ == "__main__":
    unittest.main()
