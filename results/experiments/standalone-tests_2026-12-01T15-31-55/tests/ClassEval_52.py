import unittest


import unittest

import string

class AgentTest_remove_punctuation(unittest.TestCase):

    def test_remove_punctuation_1(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.remove_punctuation("I am running in a race."),
            'I am running in a race'
        )

    def test_remove_punctuation_2(self):
        lemmatization = Lemmatization()
        result = lemmatization.remove_punctuation("Hello, world!")
        self.assertIsInstance(result, str)
        self.assertEqual(result, 'Hello world')

    def test_remove_punctuation_3(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.remove_punctuation("Wait... what?!"),
            'Wait what'
        )

    def test_remove_punctuation_4(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.remove_punctuation("I am running in a race"),
            'I am running in a race'
        )

    def test_remove_punctuation_5(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.remove_punctuation(string.punctuation),
            ''
        )

import unittest

import unittest

import string

class AgentTest_lemmatize_sentence(unittest.TestCase):

    def test_lemmatize_sentence_1(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.lemmatize_sentence("I am running in a race."),
            ['I', 'be', 'run', 'in', 'a', 'race']
        )

    def test_lemmatize_sentence_2(self):
        lemmatization = Lemmatization()
        result = lemmatization.lemmatize_sentence("Hello, world!")
        self.assertIsInstance(result, list)
        for word in result:
            self.assertIsInstance(word, str)
        self.assertEqual(result, ['Hello', 'world'])

    def test_lemmatize_sentence_3(self):
        lemmatization = Lemmatization()
        result = lemmatization.lemmatize_sentence("Wait... what?!")
        for word in result:
            for char in string.punctuation:
                self.assertNotIn(char, word)
        self.assertEqual(result, ['Wait', 'what'])

    def test_lemmatize_sentence_4(self):
        lemmatization = Lemmatization()
        self.assertEqual(lemmatization.lemmatize_sentence(""), [])

    def test_lemmatize_sentence_5(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.lemmatize_sentence("The cats are sleeping."),
            ['The', 'cat', 'be', 'sleep']
        )

import unittest

import string

class AgentTest_get_pos_tag(unittest.TestCase):

    def test_get_pos_tag_1(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.get_pos_tag("I am running in a race."),
            ['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']
        )

    def test_get_pos_tag_2(self):
        lemmatization = Lemmatization()
        result = lemmatization.get_pos_tag("Hello, world!")
        self.assertIsInstance(result, list)
        for tag in result:
            self.assertIsInstance(tag, str)
        self.assertEqual(len(result), 2)

    def test_get_pos_tag_3(self):
        lemmatization = Lemmatization()
        result = lemmatization.get_pos_tag("Wait... what?!")
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)
        for tag in result:
            self.assertIsInstance(tag, str)
            for char in string.punctuation:
                self.assertNotIn(char, tag)

    def test_get_pos_tag_4(self):
        lemmatization = Lemmatization()
        self.assertEqual(lemmatization.get_pos_tag(""), [])

    def test_get_pos_tag_5(self):
        lemmatization = Lemmatization()
        self.assertEqual(
            lemmatization.get_pos_tag("I am running in a race"),
            ['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']
        )