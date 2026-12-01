import unittest


import unittest

class AgentTest_make_move(unittest.TestCase):

    def test_make_move_1(self):
        game = GomokuGame(10)
        self.assertTrue(game.make_move(5, 5))

    def test_make_move_2(self):
        game = GomokuGame(10)
        game.make_move(2, 3)
        self.assertEqual(game.board[2][3], 'X')
        self.assertEqual(game.board[3][2], ' ')

    def test_make_move_3(self):
        game = GomokuGame(10)
        self.assertEqual(game.current_player, 'X')
        game.make_move(0, 0)
        self.assertEqual(game.current_player, 'O')
        game.make_move(0, 1)
        self.assertEqual(game.board[0][1], 'O')
        self.assertEqual(game.current_player, 'X')

    def test_make_move_4(self):
        game = GomokuGame(10)
        self.assertTrue(game.make_move(5, 5))
        self.assertFalse(game.make_move(5, 5))

    def test_make_move_5(self):
        game = GomokuGame(10)
        game.make_move(4, 4)
        self.assertEqual(game.current_player, 'O')
        self.assertFalse(game.make_move(4, 4))
        self.assertEqual(game.board[4][4], 'X')
        self.assertEqual(game.current_player, 'O')

import unittest

class AgentTest__check_five_in_a_row(unittest.TestCase):

    def test__check_five_in_a_row_1(self):
        game = GomokuGame(10)
        moves = [(5, 5), (0, 0), (5, 4), (0, 1), (5, 3), (0, 2), (5, 2), (0, 3), (5, 1)]
        for move in moves:
            game.make_move(move[0], move[1])
        self.assertTrue(game._check_five_in_a_row(5, 1, (0, 1)))

    def test__check_five_in_a_row_2(self):
        game = GomokuGame(10)
        moves = [(5, 5), (0, 0), (5, 4), (0, 1), (5, 3), (0, 2), (5, 2), (0, 3), (5, 1)]
        for move in moves:
            game.make_move(move[0], move[1])
        self.assertFalse(game._check_five_in_a_row(5, 1, (1, 1)))

    def test__check_five_in_a_row_3(self):
        game = GomokuGame(10)
        # X places four in row 0 (columns 0-3); O places four in row 9.
        game.make_move(0, 0)
        game.make_move(9, 0)
        game.make_move(0, 1)
        game.make_move(9, 1)
        game.make_move(0, 2)
        game.make_move(9, 2)
        game.make_move(0, 3)
        game.make_move(9, 3)
        self.assertFalse(game._check_five_in_a_row(0, 0, (0, 1)))

    def test__check_five_in_a_row_4(self):
        game = GomokuGame(10)
        # X places five in column 2 (rows 0-4); O places four in column 7.
        game.make_move(0, 2)
        game.make_move(0, 7)
        game.make_move(1, 2)
        game.make_move(1, 7)
        game.make_move(2, 2)
        game.make_move(2, 7)
        game.make_move(3, 2)
        game.make_move(3, 7)
        game.make_move(4, 2)
        self.assertTrue(game._check_five_in_a_row(0, 2, (1, 0)))

    def test__check_five_in_a_row_5(self):
        game = GomokuGame(10)
        # X places five on the main diagonal; O places four on the adjacent diagonal.
        game.make_move(0, 0)
        game.make_move(0, 1)
        game.make_move(1, 1)
        game.make_move(1, 2)
        game.make_move(2, 2)
        game.make_move(2, 3)
        game.make_move(3, 3)
        game.make_move(3, 4)
        game.make_move(4, 4)
        self.assertTrue(game._check_five_in_a_row(0, 0, (1, 1)))

import unittest

class AgentTest_check_winner(unittest.TestCase):

    def test_check_winner_1(self):
        # Empty board has no winner.
        game = GomokuGame(10)
        self.assertIsNone(game.check_winner())

    def test_check_winner_2(self):
        # Docstring example: X makes five in a row horizontally.
        game = GomokuGame(10)
        moves = [(5, 5), (0, 0), (5, 4), (0, 1), (5, 3), (0, 2), (5, 2), (0, 3), (5, 1)]
        for move in moves:
            game.make_move(move[0], move[1])
        self.assertEqual(game.check_winner(), 'X')

    def test_check_winner_3(self):
        # O makes five in a column vertically; X's moves never form five.
        game = GomokuGame(10)
        moves = [(0, 0), (1, 9), (0, 2), (2, 9), (0, 4), (3, 9),
                 (0, 6), (4, 9), (0, 8), (5, 9)]
        for move in moves:
            game.make_move(move[0], move[1])
        self.assertEqual(game.check_winner(), 'O')

    def test_check_winner_4(self):
        # X makes five on the main diagonal; O's four in row 0 is not five.
        game = GomokuGame(10)
        moves = [(0, 0), (0, 1), (1, 1), (0, 2), (2, 2), (0, 3),
                 (3, 3), (0, 4), (4, 4)]
        for move in moves:
            game.make_move(move[0], move[1])
        self.assertEqual(game.check_winner(), 'X')

    def test_check_winner_5(self):
        # Four in a row for each player, no five anywhere: no winner.
        game = GomokuGame(10)
        moves = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2),
                 (0, 3), (1, 3)]
        for move in moves:
            game.make_move(move[0], move[1])
        self.assertIsNone(game.check_winner())