import unittest


import unittest

import random

class AgentTest_random_food_position(unittest.TestCase):

    def test_random_food_position_1(self):
        snake = Snake(100, 100, 1, (51, 51))
        result = snake.random_food_position()
        self.assertIsNone(result)

    def test_random_food_position_2(self):
        snake = Snake(100, 100, 1, (51, 51))
        initial = snake.food_position
        changed = False
        for _ in range(30):
            snake.random_food_position()
            if snake.food_position != initial:
                changed = True
                break
        self.assertTrue(changed)

    def test_random_food_position_3(self):
        snake = Snake(100, 100, 1, (51, 51))
        for _ in range(20):
            snake.random_food_position()
            self.assertIsInstance(snake.food_position, tuple)
            self.assertEqual(len(snake.food_position), 2)

    def test_random_food_position_4(self):
        snake = Snake(100, 100, 1, (51, 51))
        head = snake.positions[0]
        for _ in range(200):
            snake.random_food_position()
            self.assertNotEqual(snake.food_position, head)

    def test_random_food_position_5(self):
        snake = Snake(100, 100, 1, (51, 51))
        body = [(10, 10), (11, 10), (12, 10), (13, 10), (14, 10)]
        snake.positions = list(body)
        for _ in range(200):
            snake.random_food_position()
            self.assertNotIn(snake.food_position, snake.positions)

import unittest

class AgentTest_reset(unittest.TestCase):

    def test_reset_1(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.length = 5
        snake.positions = [(10, 10), (11, 10), (12, 10), (13, 10), (14, 10)]
        snake.reset()
        self.assertEqual(snake.length, 1)

    def test_reset_2(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.positions = [(10, 10), (11, 10), (12, 10)]
        snake.reset()
        self.assertEqual(snake.positions, [(100 / 2, 100 / 2)])

    def test_reset_3(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.score = 300
        snake.reset()
        self.assertEqual(snake.score, 0)

    def test_reset_4(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.length = 3
        snake.positions = [(10, 10), (11, 10), (12, 10)]
        snake.score = 200
        result = snake.reset()
        self.assertIsNone(result)

    def test_reset_5(self):
        snake = Snake(100, 100, 1, (51, 51))
        initial = snake.food_position
        changed = False
        for _ in range(30):
            snake.positions = [(10, 10), (11, 10)]
            snake.reset()
            self.assertIsInstance(snake.food_position, tuple)
            self.assertEqual(len(snake.food_position), 2)
            self.assertNotIn(snake.food_position, snake.positions)
            if snake.food_position != initial:
                changed = True
        self.assertTrue(changed)

import unittest

class AgentTest_eat_food(unittest.TestCase):

    def test_eat_food_1(self):
        snake = Snake(100, 100, 1, (51, 51))
        result = snake.eat_food()
        self.assertIsNone(result)

    def test_eat_food_2(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.eat_food()
        self.assertEqual(snake.length, 2)
        snake.eat_food()
        self.assertEqual(snake.length, 3)

    def test_eat_food_3(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.eat_food()
        self.assertEqual(snake.score, 100)
        snake.score = 50
        snake.eat_food()
        self.assertEqual(snake.score, 150)

    def test_eat_food_4(self):
        snake = Snake(100, 100, 1, (51, 51))
        body = [(10, 10), (11, 10), (12, 10), (13, 10), (14, 10)]
        for _ in range(100):
            snake.positions = list(body)
            snake.eat_food()
            self.assertIsInstance(snake.food_position, tuple)
            self.assertEqual(len(snake.food_position), 2)
            self.assertNotIn(snake.food_position, snake.positions)

    def test_eat_food_5(self):
        snake = Snake(100, 100, 1, (51, 51))
        initial = snake.food_position
        changed = False
        for _ in range(30):
            snake.positions = [(10, 10), (11, 10)]
            snake.eat_food()
            if snake.food_position != initial:
                changed = True
                break
        self.assertTrue(changed)

import unittest

class AgentTest_move(unittest.TestCase):

    def test_move_1(self):
        snake = Snake(100, 100, 1, (51, 51))
        result = snake.move((1, 1))
        self.assertIsNone(result)

    def test_move_2(self):
        snake = Snake(100, 100, 1, (1, 1))
        snake.move((1, 1))
        self.assertEqual(snake.positions[0], (51, 51))

    def test_move_3(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.move((1, 1))
        self.assertNotIn(snake.food_position, snake.positions)
        self.assertGreater(snake.score, 0)

    def test_move_4(self):
        snake = Snake(100, 100, 1, (51, 51))
        snake.positions = [(10, 10), (11, 10), (12, 10)]
        snake.length = 3
        snake.score = 200
        snake.move((1, 0))
        self.assertEqual(snake.length, 1)
        self.assertEqual(snake.positions, [(100 / 2, 100 / 2)])
        self.assertEqual(snake.score, 0)

    def test_move_5(self):
        snake = Snake(100, 100, 1, (90, 90))
        snake.move((1, 1))
        self.assertEqual(snake.food_position, (90, 90))
        self.assertEqual(snake.score, 0)