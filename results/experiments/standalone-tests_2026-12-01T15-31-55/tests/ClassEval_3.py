import unittest


import itertools

import unittest

class AgentTest_select(unittest.TestCase):

    def test_select_1(self):
        ac = ArrangementCalculator([1, 2, 3, 4])
        self.assertEqual(
            ac.select(2),
            [[1, 2], [1, 3], [1, 4], [2, 1], [2, 3], [2, 4],
             [3, 1], [3, 2], [3, 4], [4, 1], [4, 2], [4, 3]]
        )

    def test_select_2(self):
        datas = [1, 2, 3, 4, 5]
        ac = ArrangementCalculator(datas)
        result = ac.select(3)
        self.assertEqual(len(result), ArrangementCalculator.count(5, 3))
        self.assertEqual(result, [list(p) for p in itertools.permutations(datas, 3)])
        for arrangement in result:
            self.assertEqual(len(arrangement), 3)
            self.assertEqual(len(set(arrangement)), 3)
            self.assertTrue(set(arrangement).issubset(set(datas)))

    def test_select_3(self):
        datas = [1, 2, 3]
        ac = ArrangementCalculator(datas)
        result = ac.select()
        self.assertEqual(len(result), ArrangementCalculator.factorial(3))
        self.assertEqual(result, [list(p) for p in itertools.permutations(datas)])
        for arrangement in result:
            self.assertEqual(sorted(arrangement), sorted(datas))

    def test_select_4(self):
        ac = ArrangementCalculator([1, 2, 3])
        self.assertEqual(ac.select(1), [[1], [2], [3]])

    def test_select_5(self):
        ac = ArrangementCalculator(['a', 'b', 'c'])
        self.assertEqual(
            ac.select(2),
            [['a', 'b'], ['a', 'c'], ['b', 'a'], ['b', 'c'], ['c', 'a'], ['c', 'b']]
        )

import itertools

import unittest

class AgentTest_select_all(unittest.TestCase):

    def test_select_all_1(self):
        ac = ArrangementCalculator([1, 2, 3])
        self.assertEqual(
            ac.select_all(),
            [[1], [2], [3], [1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2],
             [1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        )

    def test_select_all_2(self):
        datas = [1, 2, 3, 4]
        ac = ArrangementCalculator(datas)
        result = ac.select_all()
        self.assertEqual(len(result), ArrangementCalculator.count_all(4))
        self.assertEqual(len(result), 64)
        expected_count = sum(ArrangementCalculator.count(4, m) for m in range(1, 5))
        self.assertEqual(len(result), expected_count)

    def test_select_all_3(self):
        datas = [1, 2, 3, 4]
        ac = ArrangementCalculator(datas)
        result = ac.select_all()
        expected = []
        for m in range(1, len(datas) + 1):
            expected.extend([list(p) for p in itertools.permutations(datas, m)])
        self.assertEqual(result, expected)

    def test_select_all_4(self):
        datas = ['x', 'y', 'z']
        ac = ArrangementCalculator(datas)
        result = ac.select_all()
        self.assertEqual(len(result), ArrangementCalculator.count_all(len(datas)))
        for arrangement in result:
            self.assertGreaterEqual(len(arrangement), 1)
            self.assertLessEqual(len(arrangement), len(datas))
            self.assertEqual(len(set(arrangement)), len(arrangement))
            self.assertTrue(set(arrangement).issubset(set(datas)))

    def test_select_all_5(self):
        ac = ArrangementCalculator(['a'])
        self.assertEqual(ac.select_all(), [['a']])

import itertools

import unittest

class AgentTest_factorial(unittest.TestCase):

    def test_factorial_1(self):
        self.assertEqual(ArrangementCalculator.factorial(4), 24)

    def test_factorial_2(self):
        self.assertEqual(ArrangementCalculator.factorial(1), 1)
        self.assertEqual(ArrangementCalculator.factorial(2), 2)
        self.assertEqual(ArrangementCalculator.factorial(3), 6)

    def test_factorial_3(self):
        self.assertEqual(ArrangementCalculator.factorial(5), 120)
        self.assertEqual(ArrangementCalculator.factorial(10), 3628800)

    def test_factorial_4(self):
        result = ArrangementCalculator.factorial(6)
        self.assertIsInstance(result, int)
        self.assertEqual(result, 720)

    def test_factorial_5(self):
        for n in range(1, 7):
            self.assertEqual(
                ArrangementCalculator.factorial(n),
                len(list(itertools.permutations(range(n))))
            )
            self.assertEqual(
                ArrangementCalculator.count(n),
                ArrangementCalculator.factorial(n)
            )

import itertools

import unittest

class AgentTest_count(unittest.TestCase):

    def test_count_1(self):
        self.assertEqual(ArrangementCalculator.count(5, 3), 60)

    def test_count_2(self):
        result = ArrangementCalculator.count(4)
        self.assertIsInstance(result, int)
        self.assertEqual(result, 24)
        self.assertEqual(ArrangementCalculator.count(1), 1)
        self.assertEqual(ArrangementCalculator.count(5), 120)

    def test_count_3(self):
        self.assertEqual(ArrangementCalculator.count(4, 4), 24)
        self.assertEqual(ArrangementCalculator.count(3, 3), 6)
        self.assertEqual(ArrangementCalculator.count(5, 5), ArrangementCalculator.factorial(5))

    def test_count_4(self):
        self.assertEqual(ArrangementCalculator.count(4, 1), 4)
        self.assertEqual(ArrangementCalculator.count(4, 2), 12)
        self.assertEqual(ArrangementCalculator.count(4, 3), 24)

    def test_count_5(self):
        for n in range(1, 7):
            for m in range(1, n + 1):
                self.assertEqual(
                    ArrangementCalculator.count(n, m),
                    len(list(itertools.permutations(range(n), m)))
                )

import itertools

import unittest

class AgentTest_count_all(unittest.TestCase):

    def test_count_all_1(self):
        self.assertEqual(ArrangementCalculator.count_all(4), 64)

    def test_count_all_2(self):
        self.assertEqual(ArrangementCalculator.count_all(1), 1)
        self.assertEqual(ArrangementCalculator.count_all(2), 4)
        self.assertEqual(ArrangementCalculator.count_all(3), 15)

    def test_count_all_3(self):
        for n in range(1, 7):
            expected = sum(ArrangementCalculator.count(n, m) for m in range(1, n + 1))
            self.assertEqual(ArrangementCalculator.count_all(n), expected)

    def test_count_all_4(self):
        for n in range(1, 7):
            expected = sum(
                len(list(itertools.permutations(range(n), m)))
                for m in range(1, n + 1)
            )
            self.assertEqual(ArrangementCalculator.count_all(n), expected)

    def test_count_all_5(self):
        result = ArrangementCalculator.count_all(5)
        self.assertIsInstance(result, int)
        self.assertEqual(result, 325)