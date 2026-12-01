import unittest


import unittest

import random

class AgentTest_generate_mine_sweeper_map(unittest.TestCase):

    def test_generate_mine_sweeper_map_1(self):
        # The board is n*n: n rows, each with n entries.
        game = MinesweeperGame(3, 1)
        board = game.generate_mine_sweeper_map()
        self.assertEqual(len(board), 3)
        for row in board:
            self.assertEqual(len(row), 3)

    def test_generate_mine_sweeper_map_2(self):
        # Exactly k cells hold the mine marker 'X'.
        random.seed(1)
        game = MinesweeperGame(5, 7)
        board = game.generate_mine_sweeper_map()
        mine_count = sum(1 for row in board for cell in row if cell == 'X')
        self.assertEqual(mine_count, 7)

    def test_generate_mine_sweeper_map_3(self):
        # Every non-mine cell holds the number of mines among its 8 surrounding cells.
        random.seed(2)
        n = 4
        game = MinesweeperGame(n, 5)
        board = game.generate_mine_sweeper_map()
        for r in range(n):
            for c in range(n):
                if board[r][c] == 'X':
                    continue
                expected = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == 0 and dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < n and 0 <= nc < n and board[nr][nc] == 'X':
                            expected += 1
                self.assertEqual(board[r][c], expected)

    def test_generate_mine_sweeper_map_4(self):
        # With no mines, every cell is 0.
        game = MinesweeperGame(3, 0)
        board = game.generate_mine_sweeper_map()
        self.assertEqual(board, [[0, 0, 0], [0, 0, 0], [0, 0, 0]])

    def test_generate_mine_sweeper_map_5(self):
        # When every cell is a mine, every cell is 'X'.
        game = MinesweeperGame(3, 9)
        board = game.generate_mine_sweeper_map()
        self.assertEqual(board, [['X', 'X', 'X'], ['X', 'X', 'X'], ['X', 'X', 'X']])

import unittest

import unittest

import random

class AgentTest_generate_playerMap(unittest.TestCase):

    def test_generate_playerMap_1(self):
        # The player map is n*n: n rows, each with n entries, and each row is a list.
        game = MinesweeperGame(3, 1)
        player_map = game.generate_playerMap()
        self.assertIsInstance(player_map, list)
        self.assertEqual(len(player_map), 3)
        for row in player_map:
            self.assertIsInstance(row, list)
            self.assertEqual(len(row), 3)

    def test_generate_playerMap_2(self):
        # Matches the docstring example: a 3x3 board of unknown positions '-'.
        game = MinesweeperGame(3, 1)
        self.assertEqual(game.generate_playerMap(),
                         [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']])

    def test_generate_playerMap_3(self):
        # Every position on a larger board is unknown, so all n*n entries are '-'.
        n = 4
        game = MinesweeperGame(n, 3)
        player_map = game.generate_playerMap()
        self.assertEqual(len(player_map), n)
        cells = [cell for row in player_map for cell in row]
        self.assertEqual(len(cells), n * n)
        self.assertTrue(all(cell == '-' for cell in cells))

    def test_generate_playerMap_4(self):
        # The board is built from n only; the mine count k does not change the initial map.
        game_no_mines = MinesweeperGame(3, 0)
        game_all_mines = MinesweeperGame(3, 9)
        expected = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        self.assertEqual(game_no_mines.generate_playerMap(), expected)
        self.assertEqual(game_all_mines.generate_playerMap(), expected)

    def test_generate_playerMap_5(self):
        # A new game's player_map is the map produced by generate_playerMap,
        # and it reveals no mines or numbers at the start.
        game = MinesweeperGame(5, 4)
        self.assertEqual(game.player_map, game.generate_playerMap())
        for row in game.player_map:
            for cell in row:
                self.assertEqual(cell, '-')

import unittest

class AgentTest_check_won(unittest.TestCase):

    def test_check_won_1(self):
        # Docstring example: no safe cell has been revealed yet, so the game is not won.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        self.assertFalse(game.check_won(game.player_map))

    def test_check_won_2(self):
        # Every safe cell is revealed and only the mine position remains '-', so the game is won.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        won_map = [['-', 1, 0], [1, 1, 0], [0, 0, 0]]
        self.assertTrue(game.check_won(won_map))

    def test_check_won_3(self):
        # One safe cell is still unknown, so the player map contains more than just mines: not won.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        almost_won_map = [['-', 1, 0], [1, 1, 0], [0, 0, '-']]
        self.assertFalse(game.check_won(almost_won_map))

    def test_check_won_4(self):
        # The map passed in is the one checked, not the game's own player_map.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        won_map = [['-', 1, 0], [1, 1, 0], [0, 0, 0]]
        self.assertTrue(game.check_won(won_map))
        self.assertFalse(game.check_won(game.player_map))

    def test_check_won_5(self):
        # Two mines: once all safe cells are revealed and both mine positions are '-', the game is won.
        game = MinesweeperGame(3, 2)
        game.minesweeper_map = [['X', 1, 0], [1, 2, 1], [0, 1, 'X']]
        won_map = [['-', 1, 0], [1, 2, 1], [0, 1, '-']]
        self.assertTrue(game.check_won(won_map))

import unittest

import random

class AgentTest_sweep(unittest.TestCase):

    def test_sweep_1(self):
        # Docstring example: sweeping (1, 1) reveals only that position's number; the rest stays unknown.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        self.assertEqual(game.sweep(1, 1),
                         [['-', '-', '-'], ['-', 1, '-'], ['-', '-', '-']])

    def test_sweep_2(self):
        # The revealed value comes from minesweeper_map at the swept position.
        game = MinesweeperGame(3, 2)
        game.minesweeper_map = [['X', 1, 0], [1, 2, 1], [0, 1, 'X']]
        game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        self.assertEqual(game.sweep(1, 1),
                         [['-', '-', '-'], ['-', 2, '-'], ['-', '-', '-']])

    def test_sweep_3(self):
        # While the game continues, sweep returns the player map: a list of n rows, each with n entries.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        result = game.sweep(1, 1)
        self.assertIsNot(result, True)
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 3)
        for row in result:
            self.assertIsInstance(row, list)
            self.assertEqual(len(row), 3)

    def test_sweep_4(self):
        # Sweeping the last remaining safe position wins the game, so sweep returns True.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        game.player_map = [['-', 1, 0], [1, '-', 0], [0, 0, 0]]
        self.assertTrue(game.sweep(1, 1))

    def test_sweep_5(self):
        # Sweeping a position whose value is 0 reveals 0 at that position.
        game = MinesweeperGame(3, 1)
        game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        result = game.sweep(2, 2)
        self.assertEqual(result[2][2], 0)
        self.assertEqual(result[1][1], '-')