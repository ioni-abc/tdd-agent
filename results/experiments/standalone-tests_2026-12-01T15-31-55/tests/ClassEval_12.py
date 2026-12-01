import unittest


import unittest

import re

class AgentTest_create_deck(unittest.TestCase):

    def setUp(self):
        self.game = BlackjackGame()

    def test_create_deck_1(self):
        deck = self.game.create_deck()
        self.assertIsInstance(deck, list)
        self.assertEqual(len(deck), 52)

    def test_create_deck_2(self):
        deck = self.game.create_deck()
        self.assertEqual(len(set(deck)), 52)

    def test_create_deck_3(self):
        deck = self.game.create_deck()
        ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        suits = ['S', 'H', 'D', 'C']
        expected = {r + s for r in ranks for s in suits}
        self.assertEqual(set(deck), expected)
        self.assertNotIn('JOKER', deck)
        self.assertNotIn('BJ', deck)
        self.assertNotIn('RJ', deck)

    def test_create_deck_4(self):
        deck = self.game.create_deck()
        pattern = re.compile(r'^(10|[2-9]|[AJQK])[SHDC]$')
        for card in deck:
            self.assertIsInstance(card, str)
            self.assertRegex(card, pattern)

    def test_create_deck_5(self):
        first = self.game.create_deck()
        second = self.game.create_deck()
        self.assertEqual(sorted(first), sorted(second))
        self.assertNotEqual(first, second)

import unittest

class AgentTest_calculate_hand_value(unittest.TestCase):

    def setUp(self):
        self.game = BlackjackGame()

    def test_calculate_hand_value_1(self):
        # Digit cards are worth their face value, including '10'.
        self.assertEqual(self.game.calculate_hand_value(['2H', '5D', '9C']), 16)
        self.assertEqual(self.game.calculate_hand_value(['10S', '3C']), 13)

    def test_calculate_hand_value_2(self):
        # J, Q and K are each worth 10.
        self.assertEqual(self.game.calculate_hand_value(['JS']), 10)
        self.assertEqual(self.game.calculate_hand_value(['QH']), 10)
        self.assertEqual(self.game.calculate_hand_value(['KD']), 10)
        self.assertEqual(self.game.calculate_hand_value(['JS', 'QH', 'KD']), 30)

    def test_calculate_hand_value_3(self):
        # An Ace is worth 11 when the total does not exceed 21.
        self.assertEqual(self.game.calculate_hand_value(['AS']), 11)
        self.assertEqual(self.game.calculate_hand_value(['AS', '5H']), 16)

    def test_calculate_hand_value_4(self):
        # Ace becomes 1 instead of 11 when the total would exceed 21.
        self.assertEqual(self.game.calculate_hand_value(['AS', 'KH', '5D']), 16)
        # Example from the docstring: 10 + 9 + 10 + 10 + 11 = 50, Ace reduced -> 40.
        self.assertEqual(self.game.calculate_hand_value(['QD', '9D', 'JC', 'QH', 'AS']), 40)

    def test_calculate_hand_value_5(self):
        # Aces are reduced one at a time, only until the total is <= 21
        # or all Aces count as 1.
        # 11 + 11 + 9 = 31 -> one Ace reduced -> 21, which is <= 21, so stop.
        self.assertEqual(self.game.calculate_hand_value(['AS', 'AH', '9C']), 21)
        # 11 + 11 + 11 + 11 = 44 -> 34 -> 24 -> 14 after reducing all three needed Aces.
        self.assertEqual(self.game.calculate_hand_value(['AS', 'AH', 'AD', 'AC']), 14)

import unittest

class AgentTest_check_winner(unittest.TestCase):

    def setUp(self):
        self.game = BlackjackGame()

    def test_check_winner_1(self):
        # Both hands are 21 or less: the hand closer to 21 wins.
        # Player 20 (KS, JH) vs dealer 18 (KD, 8C).
        self.assertEqual(self.game.check_winner(['KS', 'JH'], ['KD', '8C']), 'Player wins')
        # Player 18 (KS, 8H) vs dealer 20 (KD, JC).
        self.assertEqual(self.game.check_winner(['KS', '8H'], ['KD', 'JC']), 'Dealer wins')

    def test_check_winner_2(self):
        # One hand exceeds 21 (bust) and the other does not: the lower hand value wins.
        # Player busts with 25 (KS, JH, 5D); dealer has 18 (KD, 8C).
        self.assertEqual(self.game.check_winner(['KS', 'JH', '5D'], ['KD', '8C']), 'Dealer wins')
        # Dealer busts with 25 (KD, JC, 5S); player has 18 (KS, 8H).
        self.assertEqual(self.game.check_winner(['KS', '8H'], ['KD', 'JC', '5S']), 'Player wins')

    def test_check_winner_3(self):
        # Both hands exceed 21: the one with the lower hand value wins.
        # Player 22 (KS, JH, 2D) vs dealer 24 (KD, QC, 4S).
        self.assertEqual(self.game.check_winner(['KS', 'JH', '2D'], ['KD', 'QC', '4S']), 'Player wins')
        # Player 25 (KS, JH, 5D) vs dealer 22 (KD, QC, 2S).
        self.assertEqual(self.game.check_winner(['KS', 'JH', '5D'], ['KD', 'QC', '2S']), 'Dealer wins')

    def test_check_winner_4(self):
        # Both hands are 21 or less; a 21 beats a lower total, including with Aces
        # counted as 1 where needed.
        # Player 21 (KS, JH, AD) vs dealer 19 (KD, 9C).
        self.assertEqual(self.game.check_winner(['KS', 'JH', 'AD'], ['KD', '9C']), 'Player wins')
        # Player 21 (AS, AH, 9C) vs dealer 19 (KS, 9H).
        self.assertEqual(self.game.check_winner(['AS', 'AH', '9C'], ['KS', '9H']), 'Player wins')
        # Player 17 (KS, 7H) vs dealer 21 (AD, KC).
        self.assertEqual(self.game.check_winner(['KS', '7H'], ['AD', 'KC']), 'Dealer wins')

    def test_check_winner_5(self):
        # Docstring example style: both hands bust, the lower hand value wins.
        # Player 40 (QD, 9D, JC, QH, AS) vs dealer 41 (QD, 9D, JC, QH, 2S).
        self.assertEqual(
            self.game.check_winner(['QD', '9D', 'JC', 'QH', 'AS'], ['QD', '9D', 'JC', 'QH', '2S']),
            'Player wins'
        )
        # Swapped: player 41 vs dealer 40 -> dealer has the lower value.
        self.assertEqual(
            self.game.check_winner(['QD', '9D', 'JC', 'QH', '2S'], ['QD', '9D', 'JC', 'QH', 'AS']),
            'Dealer wins'
        )