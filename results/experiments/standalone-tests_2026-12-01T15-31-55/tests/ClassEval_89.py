import unittest


import random

import unittest

class AgentTest__generate_cards(unittest.TestCase):

    def test__generate_cards_1(self):
        game = TwentyFourPointGame()
        game._generate_cards()
        self.assertEqual(len(game.nums), 4)

    def test__generate_cards_2(self):
        game = TwentyFourPointGame()
        game._generate_cards()
        for card in game.nums:
            self.assertIsInstance(card, int)
            self.assertNotIsInstance(card, bool)

    def test__generate_cards_3(self):
        game = TwentyFourPointGame()
        for _ in range(200):
            game._generate_cards()
            for card in game.nums:
                self.assertGreaterEqual(card, 1)
                self.assertLessEqual(card, 9)

    def test__generate_cards_4(self):
        game = TwentyFourPointGame()
        seen = set()
        for _ in range(1000):
            game._generate_cards()
            seen.update(game.nums)
        self.assertIn(1, seen)
        self.assertIn(9, seen)

    def test__generate_cards_5(self):
        game = TwentyFourPointGame()
        for _ in range(10):
            game._generate_cards()
            self.assertEqual(len(game.nums), 4)

import unittest

import random

import unittest

class AgentTest_get_my_cards(unittest.TestCase):

    def test_get_my_cards_1(self):
        game = TwentyFourPointGame()
        cards = game.get_my_cards()
        self.assertIsInstance(cards, list)

    def test_get_my_cards_2(self):
        game = TwentyFourPointGame()
        cards = game.get_my_cards()
        self.assertEqual(len(cards), 4)

    def test_get_my_cards_3(self):
        game = TwentyFourPointGame()
        cards = game.get_my_cards()
        for card in cards:
            self.assertIsInstance(card, int)
            self.assertNotIsInstance(card, bool)

    def test_get_my_cards_4(self):
        game = TwentyFourPointGame()
        for _ in range(200):
            cards = game.get_my_cards()
            self.assertEqual(len(cards), 4)
            for card in cards:
                self.assertGreaterEqual(card, 1)
                self.assertLessEqual(card, 9)

    def test_get_my_cards_5(self):
        game = TwentyFourPointGame()
        seen = set()
        for _ in range(1000):
            seen.update(game.get_my_cards())
        self.assertIn(1, seen)
        self.assertIn(9, seen)

import unittest

import random

import unittest

class AgentTest_evaluate_expression(unittest.TestCase):

    def test_evaluate_expression_1(self):
        game = TwentyFourPointGame()
        self.assertTrue(game.evaluate_expression("4*3+6+6"))

    def test_evaluate_expression_2(self):
        game = TwentyFourPointGame()
        self.assertFalse(game.evaluate_expression("1+2+3+4"))

    def test_evaluate_expression_3(self):
        game = TwentyFourPointGame()
        self.assertTrue(game.evaluate_expression("6*4"))

    def test_evaluate_expression_4(self):
        game = TwentyFourPointGame()
        result = game.evaluate_expression("2*2")
        self.assertIsInstance(result, bool)
        self.assertFalse(result)

    def test_evaluate_expression_5(self):
        game = TwentyFourPointGame()
        self.assertTrue(game.evaluate_expression("(2+4)*4"))

import unittest

class AgentTest_answer(unittest.TestCase):

    def test_answer_1(self):
        game = TwentyFourPointGame()
        game.nums = [4, 3, 6, 6]
        self.assertTrue(game.answer("4*3+6+6"))

    def test_answer_2(self):
        game = TwentyFourPointGame()
        game.nums = [1, 2, 3, 4]
        self.assertTrue(game.answer("(1+2+3)*4"))

    def test_answer_3(self):
        game = TwentyFourPointGame()
        game.nums = [9, 9, 9, 9]
        self.assertFalse(game.answer("9*9-9-9"))

    def test_answer_4(self):
        game = TwentyFourPointGame()
        game.nums = [2, 2, 6, 6]
        self.assertTrue(game.answer("2*6+2*6"))

    def test_answer_5(self):
        game = TwentyFourPointGame()
        game.nums = [4, 3, 6, 6]
        result = game.answer("4+3+6+6")
        self.assertIsInstance(result, bool)
        self.assertFalse(result)