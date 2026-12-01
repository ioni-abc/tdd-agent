import unittest


import unittest

class AgentTest_make_move(unittest.TestCase):

    def setUp(self):
        self.ttt = TicTacToe()

    def test_make_move_1(self):
        # The first move places the starting player's mark ('X') at the given position.
        self.ttt.make_move(1, 1)
        self.assertEqual(self.ttt.board[1][1], 'X')

    def test_make_move_2(self):
        # After a move, the current player's mark is switched from 'X' to 'O'.
        self.ttt.make_move(1, 1)
        self.assertEqual(self.ttt.current_player, 'O')

    def test_make_move_3(self):
        # Moves alternate between players: X, then O, then X again.
        self.ttt.make_move(0, 0)
        self.assertEqual(self.ttt.board[0][0], 'X')
        self.assertEqual(self.ttt.current_player, 'O')

        self.ttt.make_move(0, 1)
        self.assertEqual(self.ttt.board[0][1], 'O')
        self.assertEqual(self.ttt.current_player, 'X')

    def test_make_move_4(self):
        # A successful move returns a bool indicating success.
        result = self.ttt.make_move(2, 0)
        self.assertIsInstance(result, bool)
        self.assertTrue(result)

    def test_make_move_5(self):
        # A move changes only the targeted cell; all other cells stay empty.
        self.ttt.make_move(2, 2)
        for r in range(3):
            for c in range(3):
                if (r, c) == (2, 2):
                    self.assertEqual(self.ttt.board[r][c], 'X')
                else:
                    self.assertEqual(self.ttt.board[r][c], ' ')

import unittest

class AgentTest_check_winner(unittest.TestCase):

    def setUp(self):
        self.ttt = TicTacToe()

    def test_check_winner_1(self):
        # Docstring example: X completes row 1 and is reported as the winner.
        moves = [(1, 0), (2, 0), (1, 1), (2, 1), (1, 2)]
        for move in moves:
            self.ttt.make_move(move[0], move[1])
        self.assertEqual(self.ttt.check_winner(), 'X')

    def test_check_winner_2(self):
        # On an empty board there is no winner yet, so None is returned.
        self.assertIsNone(self.ttt.check_winner())

    def test_check_winner_3(self):
        # O wins by completing column 2; X never completes a line.
        moves = [(0, 0), (0, 2), (1, 0), (1, 2), (2, 1), (2, 2)]
        for row, col in moves:
            self.ttt.make_move(row, col)
        self.assertEqual(self.ttt.check_winner(), 'O')

    def test_check_winner_4(self):
        # X wins along the main diagonal (0,0), (1,1), (2,2).
        moves = [(0, 0), (0, 1), (1, 1), (0, 2), (2, 2)]
        for row, col in moves:
            self.ttt.make_move(row, col)
        self.assertEqual(self.ttt.check_winner(), 'X')

    def test_check_winner_5(self):
        # X wins along the anti-diagonal (0,2), (1,1), (2,0).
        moves = [(0, 2), (0, 0), (1, 1), (0, 1), (2, 0)]
        for row, col in moves:
            self.ttt.make_move(row, col)
        self.assertEqual(self.ttt.check_winner(), 'X')

import unittest

class AgentTest_is_board_full(unittest.TestCase):

    def setUp(self):
        self.ttt = TicTacToe()

    def test_is_board_full_1(self):
        # Docstring example: a new, empty board is not full.
        self.assertFalse(self.ttt.is_board_full())

    def test_is_board_full_2(self):
        # A board with all nine cells filled is full (draw game with no winner).
        moves = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 0),
                 (1, 2), (2, 1), (2, 0), (2, 2)]
        for row, col in moves:
            self.ttt.make_move(row, col)
        self.assertTrue(self.ttt.is_board_full())

    def test_is_board_full_3(self):
        # A board with only eight of nine cells filled is not full.
        moves = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 0),
                 (1, 2), (2, 1), (2, 0)]
        for row, col in moves:
            self.ttt.make_move(row, col)
        self.assertFalse(self.ttt.is_board_full())

    def test_is_board_full_4(self):
        # The return value is a bool, both when the board is empty and when it is full.
        self.assertIsInstance(self.ttt.is_board_full(), bool)
        moves = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 0),
                 (1, 2), (2, 1), (2, 0), (2, 2)]
        for row, col in moves:
            self.ttt.make_move(row, col)
        self.assertIsInstance(self.ttt.is_board_full(), bool)

    def test_is_board_full_5(self):
        # Two full rows and one row with a single empty cell: the board is not full.
        moves = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1),
                 (1, 2), (2, 0), (2, 1)]
        for row, col in moves:
            self.ttt.make_move(row, col)
        self.assertFalse(self.ttt.is_board_full())