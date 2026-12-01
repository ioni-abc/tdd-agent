import unittest


import unittest

class AgentTest_palindromic_length(unittest.TestCase):

    def test_palindromic_length_1(self):
        # Docstring example
        manacher = Manacher('ababa')
        self.assertEqual(manacher.palindromic_length(2, 1, 'a|b|a|b|a'), 2)

    def test_palindromic_length_2(self):
        # Expansion from the centre 'a' runs all the way to both ends of the string
        manacher = Manacher('ababa')
        self.assertEqual(manacher.palindromic_length(4, 1, 'a|b|a|b|a'), 4)

    def test_palindromic_length_3(self):
        # Expansion stops at a mismatch ('x' vs 'y') after three matching steps
        manacher = Manacher('x|a|b|a|y')
        self.assertEqual(manacher.palindromic_length(4, 1, 'x|a|b|a|y'), 3)

    def test_palindromic_length_4(self):
        # Immediate mismatch ('a' vs 'c') gives no palindromic expansion
        manacher = Manacher('abc')
        self.assertEqual(manacher.palindromic_length(1, 1, 'abc'), 0)

    def test_palindromic_length_5(self):
        # Expansion stops at the right boundary of the string
        manacher = Manacher('ababa')
        self.assertEqual(manacher.palindromic_length(6, 1, 'a|b|a|b|a'), 2)

import unittest

class AgentTest_palindromic_string(unittest.TestCase):

    def test_palindromic_string_1(self):
        # Docstring example
        manacher = Manacher('ababaxse')
        self.assertEqual(manacher.palindromic_string(), 'ababa')

    def test_palindromic_string_2(self):
        # The whole input string is a palindrome
        manacher = Manacher('racecar')
        self.assertEqual(manacher.palindromic_string(), 'racecar')

    def test_palindromic_string_3(self):
        # Single character input is its own longest palindromic substring
        manacher = Manacher('a')
        self.assertEqual(manacher.palindromic_string(), 'a')

    def test_palindromic_string_4(self):
        # Even-length palindrome in the middle of the string, unique longest
        manacher = Manacher('xyzzyqq')
        self.assertEqual(manacher.palindromic_string(), 'yzzy')

    def test_palindromic_string_5(self):
        # Longer classic example with a single unique longest palindrome
        manacher = Manacher('forgeeksskeegfor')
        self.assertEqual(manacher.palindromic_string(), 'geeksskeeg')