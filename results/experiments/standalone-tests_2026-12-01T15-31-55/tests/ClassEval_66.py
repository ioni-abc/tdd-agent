import unittest


import unittest

class AgentTest_is_hex_char(unittest.TestCase):

    def test_is_hex_char_1(self):
        # Lowercase hexadecimal letters a-f are hex digits.
        for char in 'abcdef':
            self.assertTrue(NumericEntityUnescaper.is_hex_char(char))

    def test_is_hex_char_2(self):
        # Uppercase hexadecimal letters A-F are hex digits.
        for char in 'ABCDEF':
            self.assertTrue(NumericEntityUnescaper.is_hex_char(char))

    def test_is_hex_char_3(self):
        # Decimal digits 0-9 are hexadecimal digits.
        for char in '0123456789':
            self.assertTrue(NumericEntityUnescaper.is_hex_char(char))

    def test_is_hex_char_4(self):
        # Letters beyond f/F are not hexadecimal digits.
        for char in 'gGzZxX':
            self.assertFalse(NumericEntityUnescaper.is_hex_char(char))

    def test_is_hex_char_5(self):
        # Non-alphanumeric characters that are not hex digits return False.
        for char in ' #;&-':
            self.assertFalse(NumericEntityUnescaper.is_hex_char(char))

import unittest

class AgentTest_replace(unittest.TestCase):

    def test_replace_1(self):
        # Docstring example: decimal numeric references are replaced by their characters.
        unescaper = NumericEntityUnescaper()
        self.assertEqual(unescaper.replace("&#65;&#66;&#67;"), 'ABC')

    def test_replace_2(self):
        # A string containing no numeric character references is returned unchanged.
        unescaper = NumericEntityUnescaper()
        self.assertEqual(unescaper.replace("Hello, world!"), "Hello, world!")

    def test_replace_3(self):
        # References embedded between ordinary text are replaced in place.
        unescaper = NumericEntityUnescaper()
        self.assertEqual(unescaper.replace("a&#66;c"), "aBc")

    def test_replace_4(self):
        # Hexadecimal numeric character references are also replaced by their characters.
        unescaper = NumericEntityUnescaper()
        self.assertEqual(unescaper.replace("&#x41;&#x42;"), "AB")

    def test_replace_5(self):
        # References may denote non-ASCII code points, producing the corresponding Unicode character.
        unescaper = NumericEntityUnescaper()
        self.assertEqual(unescaper.replace("&#8364;"), "\u20ac")