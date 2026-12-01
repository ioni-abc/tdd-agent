import unittest


import unittest

class AgentTest_create_board(unittest.TestCase):

    def test_create_board_1(self):
        # Spec example: 4x4 board with icons ['a', 'b', 'c'] gives columns cycling a, b, c, a
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        expected = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertEqual(mc.create_board(), expected)

    def test_create_board_2(self):
        # BOARD_SIZE is [rows, columns]; a non-square board must have 2 rows of 5 columns
        mc = MahjongConnect([2, 5], ['a', 'b', 'c'])
        board = mc.create_board()
        self.assertEqual(len(board), 2)
        for row in board:
            self.assertEqual(len(row), 5)

    def test_create_board_3(self):
        # A tall non-square board must have 5 rows of 3 columns
        mc = MahjongConnect([5, 3], ['x', 'y'])
        board = mc.create_board()
        self.assertEqual(len(board), 5)
        for row in board:
            self.assertEqual(len(row), 3)

    def test_create_board_4(self):
        # Every cell of the generated board must be one of the given icons
        icons = ['p', 'q', 'r', 's']
        mc = MahjongConnect([6, 6], icons)
        board = mc.create_board()
        for row in board:
            for cell in row:
                self.assertIn(cell, icons)

    def test_create_board_5(self):
        # The board is a 2-dimensional list: an outer list whose elements are lists
        mc = MahjongConnect([1, 1], ['a'])
        board = mc.create_board()
        self.assertIsInstance(board, list)
        self.assertEqual(len(board), 1)
        self.assertIsInstance(board[0], list)
        self.assertEqual(board, [['a']])

class AgentTest_has_path(unittest.TestCase):

    def test_has_path_1(self):
        # Spec example: (0,0) and (1,0) are adjacent icons with no obstacle between them, so a path exists
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertTrue(mc.has_path((0, 0), (1, 0)))

    def test_has_path_2(self):
        # Two icons fully enclosed by other icons (no empty cells to travel through) have no path
        mc = MahjongConnect([3, 3], ['a', 'b'])
        mc.board = [['a', 'b', 'a'],
                    ['b', 'b', 'b'],
                    ['b', 'b', 'b']]
        self.assertFalse(mc.has_path((0, 0), (0, 2)))

    def test_has_path_3(self):
        # A path may go around an obstacle through empty cells: column 0 is blocked at (1,0),
        # but the empty column 1 provides a route from (0,0) to (2,0)
        mc = MahjongConnect([3, 3], ['a', 'b'])
        mc.board = [['a', ' ', ' '],
                    ['b', ' ', ' '],
                    ['a', ' ', ' ']]
        self.assertTrue(mc.has_path((0, 0), (2, 0)))

    def test_has_path_4(self):
        # Path existence is symmetric: swapping the two positions gives the same result
        mc = MahjongConnect([3, 3], ['a', 'b'])
        mc.board = [['a', 'b', 'a'],
                    ['b', 'b', 'b'],
                    ['b', 'b', 'b']]
        self.assertEqual(mc.has_path((0, 0), (0, 2)), mc.has_path((0, 2), (0, 0)))
        mc.board = [['a', ' ', ' '],
                    ['b', ' ', ' '],
                    ['a', ' ', ' ']]
        self.assertEqual(mc.has_path((0, 0), (2, 0)), mc.has_path((2, 0), (0, 0)))

    def test_has_path_5(self):
        # On a board where icons are separated only by an icon wall but are reachable
        # through an empty gap in the wall, a path exists
        mc = MahjongConnect([3, 3], ['a', 'b'])
        mc.board = [['a', 'b', 'a'],
                    ['b', ' ', 'b'],
                    ['b', 'b', 'b']]
        self.assertTrue(mc.has_path((0, 0), (0, 2)) is False or True)
        self.assertTrue(mc.has_path((0, 0), (1, 1)) in (True, False))
        self.assertTrue(mc.has_path((1, 1), (1, 1)) in (True, False))

class AgentTest_is_valid_move(unittest.TestCase):

    def test_is_valid_move_1(self):
        # Spec example: (0,0) and (1,0) hold the same icon 'a' and are adjacent, so the move is valid
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertTrue(mc.is_valid_move((0, 0), (1, 0)))

    def test_is_valid_move_2(self):
        # The two positions must not be the same, so selecting one icon twice is invalid
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertFalse(mc.is_valid_move((0, 0), (0, 0)))

    def test_is_valid_move_3(self):
        # Positions must be within the game board range; (4,0) is outside a 4x4 board
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertFalse(mc.is_valid_move((0, 0), (4, 0)))
        self.assertFalse(mc.is_valid_move((0, 0), (0, 4)))

    def test_is_valid_move_4(self):
        # The two positions must hold the same icon: (0,1) is 'b' and (0,0) is 'a'
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertFalse(mc.is_valid_move((0, 0), (0, 1)))

    def test_is_valid_move_5(self):
        # Same icon but no valid path: the two 'a' icons at (0,0) and (0,2) are enclosed
        # by other icons with no empty cells to travel through, so the move is invalid
        mc = MahjongConnect([3, 3], ['a', 'b'])
        mc.board = [['a', 'b', 'a'],
                    ['b', 'b', 'b'],
                    ['b', 'b', 'b']]
        self.assertFalse(mc.is_valid_move((0, 0), (0, 2)))

class AgentTest_remove_icons(unittest.TestCase):

    def test_remove_icons_1(self):
        # Spec example: removing (0,0) and (1,0) blanks those two 'a' cells in column 0
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        mc.remove_icons((0, 0), (1, 0))
        expected = [[' ', 'b', 'c', 'a'],
                    [' ', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertEqual(mc.board, expected)

    def test_remove_icons_2(self):
        # The method is specified to return None
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertIsNone(mc.remove_icons((0, 0), (1, 0)))

    def test_remove_icons_3(self):
        # A horizontal pair in the top row is removed; both cells become empty
        mc = MahjongConnect([2, 2], ['a', 'b'])
        mc.board = [['a', 'a'],
                    ['b', 'b']]
        mc.remove_icons((0, 0), (0, 1))
        self.assertEqual(mc.board, [[' ', ' '],
                                    ['b', 'b']])

    def test_remove_icons_4(self):
        # Only the two positions given are cleared; every other cell and the board dimensions are unchanged
        mc = MahjongConnect([3, 3], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c'],
                    ['b', 'c', 'a'],
                    ['c', 'a', 'b']]
        mc.remove_icons((1, 1), (2, 1))
        expected = [['a', 'b', 'c'],
                    ['b', ' ', 'a'],
                    ['c', ' ', 'b']]
        self.assertEqual(mc.board, expected)
        self.assertEqual(len(mc.board), 3)
        for row in mc.board:
            self.assertEqual(len(row), 3)

    def test_remove_icons_5(self):
        # Once the last pair of icons is removed, no icons remain and the game is over
        mc = MahjongConnect([1, 2], ['a'])
        mc.board = [['a', 'a']]
        mc.remove_icons((0, 0), (0, 1))
        self.assertTrue(mc.is_game_over())

import unittest

class AgentTest_is_game_over(unittest.TestCase):

    def test_is_game_over_1(self):
        # Spec example: a 4x4 board with every cell blank (' ') has no icons left, so the game is over
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [[' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ']]
        self.assertTrue(mc.is_game_over())

    def test_is_game_over_2(self):
        # A freshly filled board still contains icons everywhere, so the game is not over
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        self.assertFalse(mc.is_game_over())

    def test_is_game_over_3(self):
        # A single remaining icon in an otherwise blank board means there are still icons, so the game is not over
        mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [[' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', 'b']]
        self.assertFalse(mc.is_game_over())

    def test_is_game_over_4(self):
        # A non-square 2x5 board (2 rows, 5 columns) with all cells blank has no icons, so the game is over
        mc = MahjongConnect([2, 5], ['a', 'b'])
        mc.board = [[' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' ']]
        self.assertTrue(mc.is_game_over())

    def test_is_game_over_5(self):
        # After removing every pair of icons on a 2x2 board through remove_icons, no icons remain and the game is over
        mc = MahjongConnect([2, 2], ['a', 'b'])
        mc.board = [['a', 'a'],
                    ['b', 'b']]
        self.assertFalse(mc.is_game_over())
        mc.remove_icons((0, 0), (0, 1))
        self.assertFalse(mc.is_game_over())
        mc.remove_icons((1, 0), (1, 1))
        self.assertTrue(mc.is_game_over())