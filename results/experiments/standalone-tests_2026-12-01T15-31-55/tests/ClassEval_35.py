import unittest


import unittest

class AgentTest_find_blank(unittest.TestCase):

    def setUp(self):
        self.puzzle = EightPuzzle([[1, 2, 3], [4, 5, 6], [7, 8, 0]])

    def test_find_blank_1(self):
        # Example from the find_blank docstring
        state = [[2, 3, 4], [5, 8, 1], [6, 0, 7]]
        self.assertEqual(self.puzzle.find_blank(state), (2, 1))

    def test_find_blank_2(self):
        # Blank in the goal position (bottom-right corner)
        state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        self.assertEqual(self.puzzle.find_blank(state), (2, 2))

    def test_find_blank_3(self):
        # Blank in the top-left corner
        state = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
        self.assertEqual(self.puzzle.find_blank(state), (0, 0))

    def test_find_blank_4(self):
        # Blank in the top-right corner
        state = [[1, 2, 0], [3, 4, 5], [6, 7, 8]]
        self.assertEqual(self.puzzle.find_blank(state), (0, 2))

    def test_find_blank_5(self):
        # Blank in the middle-left cell
        state = [[1, 2, 3], [0, 4, 5], [6, 7, 8]]
        self.assertEqual(self.puzzle.find_blank(state), (1, 0))

import unittest

class AgentTest_move(unittest.TestCase):

    def setUp(self):
        self.puzzle = EightPuzzle([[1, 2, 3], [4, 5, 6], [7, 8, 0]])

    def test_move_1(self):
        # Example from the move docstring: blank moves left
        state = [[2, 3, 4], [5, 8, 1], [6, 0, 7]]
        expected = [[2, 3, 4], [5, 8, 1], [0, 6, 7]]
        self.assertEqual(self.puzzle.move(state, 'left'), expected)

    def test_move_2(self):
        # Blank in middle-left cell moves right
        state = [[1, 2, 3], [0, 4, 5], [6, 7, 8]]
        expected = [[1, 2, 3], [4, 0, 5], [6, 7, 8]]
        self.assertEqual(self.puzzle.move(state, 'right'), expected)

    def test_move_3(self):
        # Blank in bottom-middle cell moves up
        state = [[2, 3, 4], [5, 8, 1], [6, 0, 7]]
        expected = [[2, 3, 4], [5, 0, 1], [6, 8, 7]]
        self.assertEqual(self.puzzle.move(state, 'up'), expected)

    def test_move_4(self):
        # Blank in top-right corner moves down
        state = [[1, 2, 0], [3, 4, 5], [6, 7, 8]]
        expected = [[1, 2, 5], [3, 4, 0], [6, 7, 8]]
        self.assertEqual(self.puzzle.move(state, 'down'), expected)

    def test_move_5(self):
        # Blank just left of goal-position bottom-right corner moves right, reaching the goal
        state = [[1, 2, 3], [4, 5, 6], [7, 0, 8]]
        expected = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        self.assertEqual(self.puzzle.move(state, 'right'), expected)

class AgentTest_get_possible_moves(unittest.TestCase):

    def setUp(self):
        self.puzzle = EightPuzzle([[1, 2, 3], [4, 5, 6], [7, 8, 0]])

    def test_get_possible_moves_1(self):
        # Example from the get_possible_moves docstring: blank at bottom-middle
        state = [[2, 3, 4], [5, 8, 1], [6, 0, 7]]
        expected = ['up', 'left', 'right']
        self.assertCountEqual(self.puzzle.get_possible_moves(state), expected)

    def test_get_possible_moves_2(self):
        # Blank in the centre cell: all four directions are possible
        state = [[1, 2, 3], [4, 0, 5], [6, 7, 8]]
        expected = ['up', 'down', 'left', 'right']
        self.assertCountEqual(self.puzzle.get_possible_moves(state), expected)

    def test_get_possible_moves_3(self):
        # Blank in top-left corner: only down and right are possible
        state = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
        expected = ['down', 'right']
        self.assertCountEqual(self.puzzle.get_possible_moves(state), expected)

    def test_get_possible_moves_4(self):
        # Blank in goal position (bottom-right corner): only up and left are possible
        state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        expected = ['up', 'left']
        self.assertCountEqual(self.puzzle.get_possible_moves(state), expected)

    def test_get_possible_moves_5(self):
        # Blank in middle-left cell: up, down and right are possible
        state = [[1, 2, 3], [0, 4, 5], [6, 7, 8]]
        expected = ['up', 'down', 'right']
        self.assertCountEqual(self.puzzle.get_possible_moves(state), expected)

class AgentTest_solve(unittest.TestCase):

    def setUp(self):
        self.puzzle = EightPuzzle([[1, 2, 3], [4, 5, 6], [7, 8, 0]])
        self.valid_directions = {'up', 'down', 'left', 'right'}

    def _apply_path(self, start, path):
        state = start
        for direction in path:
            state = self.puzzle.move(state, direction)
        return state

    def test_solve_1(self):
        # Example from the solve docstring: one move to the right reaches the goal
        puzzle = EightPuzzle([[1, 2, 3], [4, 5, 6], [7, 0, 8]])
        self.assertEqual(puzzle.solve(), ['right'])

    def test_solve_2(self):
        # Blank in middle-right cell, one move down reaches the goal
        puzzle = EightPuzzle([[1, 2, 3], [4, 5, 0], [7, 8, 6]])
        self.assertEqual(puzzle.solve(), ['down'])

    def test_solve_3(self):
        # Scrambled from the goal by 'up', 'left', 'up'; the shortest solution has 3 moves
        # and applying the returned path to the initial state must reach the goal
        start = [[1, 0, 3], [4, 2, 5], [7, 8, 6]]
        puzzle = EightPuzzle(start)
        path = puzzle.solve()
        self.assertIsInstance(path, list)
        self.assertEqual(len(path), 3)
        self.assertEqual(self._apply_path(start, path), puzzle.goal_state)

    def test_solve_4(self):
        # Scrambled from the goal by 'left', 'up'; the shortest solution has 2 moves
        start = [[1, 0, 3], [4, 5, 6], [7, 2, 8]]
        puzzle = EightPuzzle(start)
        path = puzzle.solve()
        self.assertIsInstance(path, list)
        self.assertEqual(len(path), 2)
        self.assertEqual(self._apply_path(start, path), puzzle.goal_state)

    def test_solve_5(self):
        # Every element of the returned path must be one of the four direction strings
        start = [[1, 0, 3], [4, 2, 5], [7, 8, 6]]
        puzzle = EightPuzzle(start)
        path = puzzle.solve()
        for direction in path:
            self.assertIsInstance(direction, str)
            self.assertIn(direction, self.valid_directions)