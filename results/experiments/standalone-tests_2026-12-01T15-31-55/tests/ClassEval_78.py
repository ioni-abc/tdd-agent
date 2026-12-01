import unittest


import unittest

class AgentTest_split_sentences(unittest.TestCase):

    def setUp(self):
        self.ss = SplitSentence()

    def test_split_sentences_1(self):
        # Docstring example
        result = self.ss.split_sentences("aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?")
        self.assertEqual(result, ['aaa aaaa.', 'bb bbbb bbb?', 'cccc cccc.', 'dd ddd?'])

    def test_split_sentences_2(self):
        # Sentences ending with '?' and '.' separated by a space
        result = self.ss.split_sentences("Is it ready? Yes it is.")
        self.assertEqual(result, ['Is it ready?', 'Yes it is.'])

    def test_split_sentences_3(self):
        # "Mr." ends with a period but is not a sentence end
        result = self.ss.split_sentences("Mr. Smith went home. He was tired.")
        self.assertEqual(result, ['Mr. Smith went home.', 'He was tired.'])

    def test_split_sentences_4(self):
        # A single sentence ending with '.' at the end of the string
        result = self.ss.split_sentences("Hello world.")
        self.assertEqual(result, ['Hello world.'])

    def test_split_sentences_5(self):
        # Several one-word sentences in a row, mixing '.' and '?'
        result = self.ss.split_sentences("Go. Stop? Wait.")
        self.assertEqual(result, ['Go.', 'Stop?', 'Wait.'])

import unittest

class AgentTest_count_words(unittest.TestCase):

    def setUp(self):
        self.ss = SplitSentence()

    def test_count_words_1(self):
        # Docstring example
        result = self.ss.count_words("abc def")
        self.assertEqual(result, 2)

    def test_count_words_2(self):
        # A single word is counted as one word
        result = self.ss.count_words("hello")
        self.assertEqual(result, 1)

    def test_count_words_3(self):
        # Standalone punctuation marks are not counted as words
        result = self.ss.count_words("abc . def ?")
        self.assertEqual(result, 2)

    def test_count_words_4(self):
        # Numbers are not counted as words
        result = self.ss.count_words("there are 3 apples and 12 pears")
        self.assertEqual(result, 5)

    def test_count_words_5(self):
        # Mixed numbers and punctuation marks are excluded, only words are counted
        result = self.ss.count_words("2024 , abc ! def 7 ghi .")
        self.assertEqual(result, 3)

import unittest

class AgentTest_process_text_file(unittest.TestCase):

    def setUp(self):
        self.ss = SplitSentence()

    def test_process_text_file_1(self):
        # Docstring example: sentences have 2, 3, 4 and 2 words, longest has 4
        result = self.ss.process_text_file("aaa aaaa. bb bbbb bbb? cccc ccccccc cc ccc. dd ddd?")
        self.assertEqual(result, 4)

    def test_process_text_file_2(self):
        # A single sentence: its word count is the result
        result = self.ss.process_text_file("Hello world.")
        self.assertEqual(result, 2)

    def test_process_text_file_3(self):
        # The longest sentence comes first: "Stop right now please?" has 4 words
        result = self.ss.process_text_file("Stop right now please? Go. Wait.")
        self.assertEqual(result, 4)

    def test_process_text_file_4(self):
        # "Mr." does not end a sentence, so "Mr. Smith went home." is one 4-word sentence
        result = self.ss.process_text_file("Mr. Smith went home. He was tired.")
        self.assertEqual(result, 4)

    def test_process_text_file_5(self):
        # Numbers and punctuation marks are not counted as words:
        # "Hi there." has 2 words, "2024 , abc ! def 7 ghi ." has 3 words
        result = self.ss.process_text_file("Hi there. 2024 , abc ! def 7 ghi .")
        self.assertEqual(result, 3)