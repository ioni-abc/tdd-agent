import unittest


import unittest

class AgentTest_construct_stop_word_list(unittest.TestCase):

    def test_construct_stop_word_list_1(self):
        processor = NLPDataProcessor()
        self.assertEqual(processor.construct_stop_word_list(), ['a', 'an', 'the'])

    def test_construct_stop_word_list_2(self):
        processor = NLPDataProcessor()
        result = processor.construct_stop_word_list()
        self.assertIsInstance(result, list)

    def test_construct_stop_word_list_3(self):
        processor = NLPDataProcessor()
        result = processor.construct_stop_word_list()
        self.assertEqual(len(result), 3)

    def test_construct_stop_word_list_4(self):
        processor = NLPDataProcessor()
        result = processor.construct_stop_word_list()
        for word in ['a', 'an', 'the']:
            self.assertIn(word, result)

    def test_construct_stop_word_list_5(self):
        # Docstring example calls the method on the class directly.
        self.assertEqual(NLPDataProcessor.construct_stop_word_list(), ['a', 'an', 'the'])

import unittest

class AgentTest_remove_stop_words(unittest.TestCase):

    def test_remove_stop_words_1(self):
        processor = NLPDataProcessor()
        result = processor.remove_stop_words(['This is a test.'], ['a', 'an', 'the'])
        self.assertEqual(result, [['This', 'is', 'test.']])

    def test_remove_stop_words_2(self):
        processor = NLPDataProcessor()
        result = processor.remove_stop_words(['The cat sat on a mat.'], ['a', 'an', 'the'])
        self.assertEqual(result, [['cat', 'sat', 'on', 'mat.']])

    def test_remove_stop_words_3(self):
        processor = NLPDataProcessor()
        result = processor.remove_stop_words(
            ['This is a test.', 'An apple and the pear.'], ['a', 'an', 'the']
        )
        self.assertEqual(result, [['This', 'is', 'test.'], ['apple', 'and', 'pear.']])

    def test_remove_stop_words_4(self):
        processor = NLPDataProcessor()
        result = processor.remove_stop_words(['This is a test.'], [])
        self.assertEqual(result, [['This', 'is', 'a', 'test.']])

    def test_remove_stop_words_5(self):
        processor = NLPDataProcessor()
        result = processor.remove_stop_words([], ['a', 'an', 'the'])
        self.assertEqual(result, [])

import unittest

class AgentTest_process(unittest.TestCase):

    def test_process_1(self):
        # Docstring example.
        processor = NLPDataProcessor()
        result = processor.process(['This is a test.'])
        self.assertEqual(result, [['This', 'is', 'test.']])

    def test_process_2(self):
        processor = NLPDataProcessor()
        result = processor.process([])
        self.assertEqual(result, [])

    def test_process_3(self):
        processor = NLPDataProcessor()
        result = processor.process(['an apple and the pear.', 'this is a test.'])
        self.assertEqual(result, [['apple', 'and', 'pear.'], ['this', 'is', 'test.']])

    def test_process_4(self):
        processor = NLPDataProcessor()
        result = processor.process(['a cat', 'the dog', 'bird'])
        self.assertEqual(result, [['cat'], ['dog'], ['bird']])
        self.assertEqual(len(result), 3)

    def test_process_5(self):
        processor = NLPDataProcessor()
        result = processor.process(['an apple is another fruit'])
        self.assertEqual(result, [['apple', 'is', 'another', 'fruit']])