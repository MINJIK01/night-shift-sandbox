import unittest

from textstats.longest_line import longest_line


class LongestLineTest(unittest.TestCase):
    def test_returns_longest_line_length(self):
        self.assertEqual(longest_line("ab\nabcd\nabc"), 4)

    def test_empty_text_is_zero(self):
        self.assertEqual(longest_line(""), 0)

    def test_trailing_newline_not_counted(self):
        self.assertEqual(longest_line("abc\n"), 3)

    def test_crlf_not_counted(self):
        self.assertEqual(longest_line("abc\r\nde"), 3)


if __name__ == "__main__":
    unittest.main()
