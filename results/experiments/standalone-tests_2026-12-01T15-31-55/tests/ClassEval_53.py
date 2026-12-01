import unittest


import unittest

class AgentTest_add_word(unittest.TestCase):

    def test_add_word_1(self):
        longest_word = LongestWord()
        longest_word.add_word('A')
        self.assertEqual(longest_word.word_list, ['A'])

    def test_add_word_2(self):
        longest_word = LongestWord()
        longest_word.add_word('A')
        longest_word.add_word('aM')
        longest_word.add_word('student')
        self.assertEqual(longest_word.word_list, ['A', 'aM', 'student'])

    def test_add_word_3(self):
        longest_word = LongestWord()
        longest_word.add_word('am')
        longest_word.add_word('am')
        self.assertEqual(longest_word.word_list, ['am', 'am'])
        self.assertEqual(len(longest_word.word_list), 2)

    def test_add_word_4(self):
        longest_word = LongestWord()
        longest_word.add_word('aM')
        self.assertIn('aM', longest_word.word_list)
        self.assertNotIn('am', longest_word.word_list)
        self.assertNotIn('AM', longest_word.word_list)

    def test_add_word_5(self):
        longest_word = LongestWord()
        longest_word.add_word('A')
        self.assertEqual(len(longest_word.word_list), 1)
        longest_word.add_word('aM')
        self.assertEqual(len(longest_word.word_list), 2)
        self.assertEqual(longest_word.word_list[0], 'A')
        self.assertEqual(longest_word.word_list[1], 'aM')

import unittest

class AgentTest_find_longest_word(unittest.TestCase):

    def test_find_longest_word_1(self):
        longest_word = LongestWord()
        longest_word.add_word('A')
        longest_word.add_word('aM')
        self.assertEqual(longest_word.find_longest_word('I am a student.'), 'a')

    def test_find_longest_word_2(self):
        longest_word = LongestWord()
        self.assertEqual(longest_word.find_longest_word('I am a student.'), '')

    def test_find_longest_word_3(self):
        longest_word = LongestWord()
        longest_word.add_word('am')
        self.assertEqual(longest_word.find_longest_word('I AM here'), '')

    def test_find_longest_word_4(self):
        longest_word = LongestWord()
        longest_word.add_word('hello')
        longest_word.add_word('world')
        self.assertEqual(longest_word.find_longest_word('Hello, world!'), 'world')

    def test_find_longest_word_5(self):
        longest_word = LongestWord()
        longest_word.add_word('cat')
        longest_word.add_word('catalog')
        longest_word.add_word('dog')
        self.assertEqual(
            longest_word.find_longest_word('The catalog has a cat and a dog.'),
            'catalog'
        )