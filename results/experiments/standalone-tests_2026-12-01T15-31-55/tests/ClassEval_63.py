import unittest


import unittest

from collections import Counter

class AgentTest_calculate_word_frequency(unittest.TestCase):

    def test_calculate_word_frequency_1(self):
        processor = NLPDataProcessor2()
        words_list = [['this', 'is', 'a', 'test'], ['this', 'is', 'another', 'test']]
        expected = {'this': 2, 'is': 2, 'test': 2, 'a': 1, 'another': 1}
        self.assertEqual(processor.calculate_word_frequency(words_list), expected)

    def test_calculate_word_frequency_2(self):
        processor = NLPDataProcessor2()
        words_list = [['a'] * 6 + ['b'] * 5 + ['c'] * 4 + ['d'] * 3 + ['e'] * 2 + ['f'] * 1]
        result = processor.calculate_word_frequency(words_list)
        self.assertEqual(len(result), 5)
        self.assertEqual(result, {'a': 6, 'b': 5, 'c': 4, 'd': 3, 'e': 2})
        self.assertNotIn('f', result)

    def test_calculate_word_frequency_3(self):
        processor = NLPDataProcessor2()
        words_list = [['x', 'y', 'y', 'y', 'z', 'z']]
        result = processor.calculate_word_frequency(words_list)
        self.assertEqual(result, {'y': 3, 'z': 2, 'x': 1})
        self.assertEqual(list(result.keys()), ['y', 'z', 'x'])
        values = list(result.values())
        self.assertEqual(values, sorted(values, reverse=True))

    def test_calculate_word_frequency_4(self):
        processor = NLPDataProcessor2()
        words_list = [['hello', 'world', 'hello']]
        expected = {'hello': 2, 'world': 1}
        self.assertEqual(processor.calculate_word_frequency(words_list), expected)

    def test_calculate_word_frequency_5(self):
        processor = NLPDataProcessor2()
        words_list = [['a', 'a', 'a'], ['a', 'b'], ['b', 'c'], ['c', 'd', 'e']]
        result = processor.calculate_word_frequency(words_list)
        self.assertEqual(result, {'a': 4, 'b': 2, 'c': 2, 'd': 1, 'e': 1})
        self.assertEqual(list(result.keys())[0], 'a')
        self.assertEqual(sum(result.values()), 10)

import unittest

from collections import Counter

class AgentTest_process_data(unittest.TestCase):

    def test_process_data_1(self):
        processor = NLPDataProcessor2()
        result = processor.process_data(['This is a test.'])
        self.assertEqual(result, [['this', 'is', 'a', 'test']])

    def test_process_data_2(self):
        processor = NLPDataProcessor2()
        result = processor.process_data(['Hello world', 'Foo bar baz'])
        self.assertEqual(result, [['hello', 'world'], ['foo', 'bar', 'baz']])

    def test_process_data_3(self):
        processor = NLPDataProcessor2()
        result = processor.process_data(['Python 3.11 rocks!!!'])
        self.assertEqual(result, [['python', 'rocks']])

    def test_process_data_4(self):
        processor = NLPDataProcessor2()
        result = processor.process_data(['ALL CAPS Mixed'])
        self.assertEqual(result, [['all', 'caps', 'mixed']])

    def test_process_data_5(self):
        processor = NLPDataProcessor2()
        self.assertEqual(processor.process_data([]), [])

import unittest

class AgentTest_process(unittest.TestCase):

    def test_process_1(self):
        processor = NLPDataProcessor2()
        string_list = ['This is a test.', 'This is another test.']
        expected = {'this': 2, 'is': 2, 'test': 2, 'a': 1, 'another': 1}
        self.assertEqual(processor.process(string_list), expected)

    def test_process_2(self):
        processor = NLPDataProcessor2()
        string_list = [' '.join(['a'] * 6 + ['b'] * 5 + ['c'] * 4 + ['d'] * 3 + ['e'] * 2 + ['f'])]
        result = processor.process(string_list)
        self.assertEqual(len(result), 5)
        self.assertEqual(result, {'a': 6, 'b': 5, 'c': 4, 'd': 3, 'e': 2})
        self.assertNotIn('f', result)

    def test_process_3(self):
        processor = NLPDataProcessor2()
        string_list = ['Python 3.11 rocks!!!', 'ROCKS, python?']
        expected = {'python': 2, 'rocks': 2}
        self.assertEqual(processor.process(string_list), expected)

    def test_process_4(self):
        processor = NLPDataProcessor2()
        self.assertEqual(processor.process([]), {})

    def test_process_5(self):
        processor = NLPDataProcessor2()
        string_list = ['x y y y z z']
        result = processor.process(string_list)
        self.assertEqual(result, {'y': 3, 'z': 2, 'x': 1})
        self.assertEqual(list(result.keys()), ['y', 'z', 'x'])
        values = list(result.values())
        self.assertEqual(values, sorted(values, reverse=True))