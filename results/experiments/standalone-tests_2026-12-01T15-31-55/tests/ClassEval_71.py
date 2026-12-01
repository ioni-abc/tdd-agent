import unittest


import unittest

class AgentTest_init_game(unittest.TestCase):

    def test_init_game_1(self):
        # Example from the specification docstring
        game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])
        self.assertEqual(game.targets, [(3, 3)])
        self.assertEqual(game.boxes, [(2, 2)])
        self.assertEqual(game.player_row, 1)
        self.assertEqual(game.player_col, 1)

    def test_init_game_2(self):
        # Player position is taken from the 'O' character, wherever it is on the map
        game = PushBoxGame(["#####", "#   #", "#X G#", "#  O#", "#####"])
        self.assertEqual(game.player_row, 3)
        self.assertEqual(game.player_col, 3)

    def test_init_game_3(self):
        # Player on the top row, first column area
        game = PushBoxGame(["#O###", "#   #", "# X #", "#G  #", "#####"])
        self.assertEqual(game.player_row, 0)
        self.assertEqual(game.player_col, 1)

    def test_init_game_4(self):
        # Multiple boxes and multiple targets are all recorded
        game = PushBoxGame(["######", "#O   #", "# X G#", "#  X G#", "######"])
        self.assertEqual(sorted(game.boxes), sorted([(2, 2), (3, 3)]))
        self.assertEqual(sorted(game.targets), sorted([(2, 4), (3, 4)]))
        self.assertEqual(game.player_row, 1)
        self.assertEqual(game.player_col, 1)

    def test_init_game_5(self):
        # Walls and empty spaces are not recorded as boxes or targets
        game = PushBoxGame(["#####", "#O  #", "#   #", "#   #", "#####"])
        self.assertEqual(game.boxes, [])
        self.assertEqual(game.targets, [])
        self.assertEqual(game.player_row, 1)
        self.assertEqual(game.player_col, 1)

import unittest

class AgentTest_check_win(unittest.TestCase):

    def test_check_win_1(self):
        # Initial state from the specification example: the box is not on the target
        game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])
        self.assertFalse(game.check_win())
        self.assertFalse(game.is_game_over)

    def test_check_win_2(self):
        # The single box is placed on the single target, so the game is won
        game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])
        game.boxes = [(3, 3)]
        self.assertTrue(game.check_win())
        self.assertTrue(game.is_game_over)

    def test_check_win_3(self):
        # Two targets, two boxes, but only one box is on a target: not won
        game = PushBoxGame(["######", "#O   #", "# X G#", "#  X G#", "######"])
        game.boxes = [(2, 4), (3, 3)]
        self.assertFalse(game.check_win())
        self.assertFalse(game.is_game_over)

    def test_check_win_4(self):
        # Two targets, both boxes are on targets: the game is won
        game = PushBoxGame(["######", "#O   #", "# X G#", "#  X G#", "######"])
        game.boxes = [(2, 4), (3, 4)]
        self.assertTrue(game.check_win())
        self.assertTrue(game.is_game_over)

    def test_check_win_5(self):
        # is_game_over is updated to reflect the current state when a box leaves its target
        game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])
        game.boxes = [(3, 3)]
        self.assertTrue(game.check_win())
        self.assertTrue(game.is_game_over)
        game.boxes = [(2, 2)]
        self.assertFalse(game.check_win())
        self.assertFalse(game.is_game_over)

import unittest

class AgentTest_move(unittest.TestCase):

    def test_move_1(self):
        # The full sequence from the specification docstring example:
        # only the final move pushes the box onto the target and wins the game.
        game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])
        self.assertFalse(game.move('d'))
        self.assertFalse(game.move('s'))
        self.assertFalse(game.move('a'))
        self.assertFalse(game.move('s'))
        self.assertTrue(game.move('d'))

    def test_move_2(self):
        # Moving into a wall is not possible: the player stays where it was and the game is not won.
        game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])
        self.assertFalse(game.move('w'))
        self.assertEqual(game.player_row, 1)
        self.assertEqual(game.player_col, 1)
        self.assertEqual(game.boxes, [(2, 2)])

    def test_move_3(self):
        # Moving onto an empty cell updates the player's position;
        # moving into a box pushes the box one cell further in the same direction.
        game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])
        self.assertFalse(game.move('d'))
        self.assertEqual(game.player_row, 1)
        self.assertEqual(game.player_col, 2)
        self.assertFalse(game.move('s'))
        self.assertEqual(game.player_row, 2)
        self.assertEqual(game.player_col, 2)
        self.assertEqual(game.boxes, [(3, 2)])

    def test_move_4(self):
        # A box cannot be pushed into a wall: the box and the player both stay in place.
        game = PushBoxGame(["####", "#OX#", "# G#", "####"])
        self.assertFalse(game.move('d'))
        self.assertEqual(game.player_row, 1)
        self.assertEqual(game.player_col, 1)
        self.assertEqual(game.boxes, [(1, 2)])

    def test_move_5(self):
        # Pushing the only box onto the only target in one move wins the game immediately.
        game = PushBoxGame(["#####", "#OXG#", "#####"])
        self.assertTrue(game.move('d'))
        self.assertEqual(game.boxes, [(1, 3)])